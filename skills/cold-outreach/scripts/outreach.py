"""Offline review of UTF-8 CSV. No network, mailbox, or sending functionality."""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from urllib.parse import urlsplit

DOMAIN = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")
BLOCK = {"optout", "complaint", "hard_bounce", "do_not_contact"}
TRACKS = {"client": ("qualified", "proposal", "won", "paid"),
          "career": ("screen", "interview", "offer", "accepted")}
REPLIES = {"none", "positive", "referral", "negative", "later", "auto", "optout", "complaint"}

def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, strict=True)
        fields = [x.strip().lower() for x in reader.fieldnames or ()]
        if not fields or "" in fields or len(set(fields)) != len(fields):
            raise ValueError("Missing or duplicate CSV headers")
        reader.fieldnames = fields
        data = []
        for i, r in enumerate(reader, 2):
            if None in r or None in r.values():
                raise ValueError(f"CSV record {i} has wrong field count")
            data.append(defaultdict(str, {k: v.strip() for k, v in r.items()}))
        return fields, data

def address(x):
    local, _, dom = x.rpartition("@")
    return bool(re.fullmatch(r"[a-z0-9_+.'%-]{1,64}", local) and
                not local.startswith(".") and not local.endswith(".") and
                ".." not in local and DOMAIN.fullmatch(dom))

def url(x):
    try:
        u = urlsplit(x)
        return u.scheme in {"http", "https"} and bool(u.hostname) and not u.username
    except ValueError:
        return False

def key(r):
    return r["email"].lower(), r["domain"].lower().rstrip(".")

def suffixes(dom):
    return {".".join(dom.split(".")[i:]) for i in range(dom.count("."))}

def triage(a):
    fields, data = rows(a.csv)
    if "email" not in fields:
        raise ValueError("Map the email column or use the bundled template")
    blocks, companies = set(), set()
    if a.suppression:
        headers, prior = rows(a.suppression)
        if set(headers) != {"email", "domain"}:
            raise ValueError("Suppression file must use email,domain headers")
        for i, r in enumerate(prior, 2):
            e, d = key(r)
            if bool(e) == bool(d) or (e and not address(e)) or (d and not DOMAIN.fullmatch(d)):
                raise ValueError(f"Review suppression record {i}. Use exactly one valid field")
            (blocks if e else companies).add(e or d)
    active, contacted = set(), set()
    for i, r in enumerate(data, 2):
        e, d = key(r)
        if {r["state"].lower(), r["reply"].lower()} & BLOCK:
            if not address(e):
                raise ValueError(f"Resolve blocked address in record {i} before review")
            blocks.add(e)
        if (r["touches"] not in {"", "0"} or r["state"].lower() not in {"new", ""}
                or r["reply"].lower() not in {"", "none"} or r["stage"] not in {"", "none"}):
            contacted.add(e)
            if d:
                active.add(d)
    seen, selected = set(), set()
    results = []
    for i, r in enumerate(data, 2):
        e, d = key(r)
        why = []
        if (e in blocks or (suffixes(e.rpartition("@")[2]) | suffixes(d)) & companies):
            status, why = "suppress", ["blocked"]
        elif e in contacted and e:
            status, why = "hold", ["prior_activity"]
        else:
            if not a.suppression:
                why.append("no_suppression_file")
            if not address(e):
                why.append("check_address")
            if not DOMAIN.fullmatch(d):
                why.append("check_company_domain")
            if not r["company"] or r["track"] not in TRACKS:
                why.append("company_or_track")
            if r["route"] not in {"invited", "permitted"}:
                why.append("check_channel")
            if not url(r["source_url"]) or not url(r["proof_url"]):
                why.append("source_or_proof")
            if not r["signal"] or not r["angle"]:
                why.append("research")
            try:
                if not 0 <= (a.as_of - date.fromisoformat(r["checked"])).days <= 14:
                    why.append("refresh")
            except ValueError:
                why.append("check_date")
            if r["review"] != "checked" or r["state"] != "new" or r["touches"] != "0":
                why.append("manual_review")
            if e in seen:
                why.append("duplicate")
            if d in selected or d in active:
                why.append("company_already_in_play")
            status = "hold" if why else "draft_candidate"
            if not why:
                seen.add(e)
                selected.add(d)
        results.append(dict(record=i, decision=status, reasons=why))
    return {"counts": dict(Counter(r["decision"] for r in results)), "records": results}

def report(a):
    fields, data = rows(a.csv)
    if not {"email","track","state","touches","reply","stage","variant","received","currency"} <= set(fields):
        raise ValueError("Use the lead template headers for reporting")
    seen, groups, money = set(), defaultdict(Counter), defaultdict(lambda: defaultdict(Decimal))
    for i, r in enumerate(data, 2):
        e, _ = key(r)
        if r["touches"] == "0":
            if r["received"] or r["reply"] not in {"", "none"} or r["stage"] not in {"", "none"}:
                raise ValueError(f"Unexpected outcome on unsent record {i}")
            continue
        t, reply, stage = r["track"], r["reply"], r["stage"]
        if (not address(e) or e in seen or t not in TRACKS or reply not in REPLIES or
                not re.fullmatch(r"[1-9][0-9]*", r["touches"]) or stage not in ("none", *TRACKS[t])):
            raise ValueError(f"Check unique recipient, track, touches, reply and stage in record {i}")
        seen.add(e)
        group = (t, r["variant"] or "unlabeled")
        c = groups[group]
        c["attempted"] += 1
        c["messages"] += int(r["touches"])
        c["hard_bounces"] += r["state"] == "hard_bounce"
        c["human"] += reply not in {"none", "auto"}
        c["positive"] += reply == "positive"
        c["reply_" + reply] += 1
        c["stage_" + stage] += 1
        if r["received"] or stage == "paid":
            if (stage != "paid" or not re.fullmatch("[A-Z]{3}", r["currency"])
                    or not re.fullmatch(r"[0-9]{1,15}(?:\.[0-9]{1,4})?", r["received"])
                    or Decimal(r["received"]) <= 0):
                raise ValueError(f"Review cash amount, currency and paid stage at record {i}")
            money[group][r["currency"]] += Decimal(r["received"])
    out = []
    for g, c in sorted(groups.items()):
        out.append(dict(track=g[0], variant=g[1], counts=dict(c),
                        positive_per_attempted=round(c["positive"]/c["attempted"], 5),
                        cash={k: str(v) for k, v in money[g].items()}))
    return out

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["triage", "report"])
    p.add_argument("csv")
    p.add_argument("--suppression")
    p.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    args = p.parse_args()
    try:
        print(json.dumps((triage if args.mode == "triage" else report)(args), indent=2))
    except (ValueError, OSError, csv.Error, InvalidOperation) as exc:
        sys.exit(str(exc))
