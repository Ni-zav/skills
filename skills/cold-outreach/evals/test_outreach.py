"""Exercise the local CLI with synthetic records only."""
import csv
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TestOutreach(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.leads = Path(scratch.name) / 'leads.csv'
        self.blocked = self.leads.with_name('suppression.csv')
        self.blocked.write_text('email,domain\n,blocked.test\nno@agency.test,\n', encoding='utf-8')

    def records(self, *rows):
        with (ROOT / 'assets/leads.csv').open(encoding='utf-8') as f:
            keys = next(csv.reader(f))
        with self.leads.open('w', newline='', encoding='utf-8-sig') as out:
            writer = csv.DictWriter(out, keys)
            writer.writeheader()
            for i, change in enumerate(rows):
                record = dict(company='Studio', domain=f's{i}.test', email=f'team@s{i}.test',
                              track='client', route='invited', source_url='https://studio.test/jobs',
                              checked='2026-12-20', signal='Open call for export tools',
                              proof_url='https://example.test/demo', angle='Check shot lists',
                              review='checked', state='new', touches=0, reply='none', stage='none')
                writer.writerow({**record, **change})

    def cli(self, mode='triage', suppression=True, error=False):
        cmd = [sys.executable, str(ROOT / 'scripts/outreach.py'), mode, str(self.leads),
               '--as-of', '2026-12-27']
        if suppression:
            cmd += ['--suppression', str(self.blocked)]
        run = subprocess.run(cmd, text=True, capture_output=True, check=False)
        if error:
            self.assertNotEqual(run.returncode, 0)
            return run.stderr
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_late_optout_and_domain(self):
        self.records({}, dict(email='TEAM@s0.test', reply='optout'),
                     dict(email='a@sub.blocked.test'), dict(email='NO@agency.test'))
        self.assertEqual(self.cli()['counts'], {'suppress': 4})

    def test_repeated_contact_and_company(self):
        self.records({}, dict(domain='s0.test'), dict(email='Team@s0.test'),
                     dict(domain='s4.test'), dict(touches=1, state='sent'))
        before = self.leads.read_bytes()
        result = self.cli()
        self.assertEqual(result['counts'], {'draft_candidate': 1, 'hold': 4})
        self.assertEqual(result, self.cli())
        self.assertEqual(before, self.leads.read_bytes())
        self.assertNotIn('@', json.dumps(result))

    def test_holds(self):
        self.records({}, dict(checked='2026-12-12'), dict(checked='2026-12-28'),
                     dict(route='form'), dict(review='pending'), dict(email=''), dict(signal=''))
        self.assertEqual(self.cli(suppression=False)['counts'], {'hold': 7})
        self.assertEqual(self.cli()['counts'], {'hold': 6, 'draft_candidate': 1})

    def test_bad_suppression(self):
        self.records({})
        self.blocked.write_text('email,domain\nx@test.test,test.test\n', encoding='utf-8')
        self.assertIn('suppression', self.cli(error=True))

    def test_funnel(self):
        self.records(dict(touches=2, state='replied', reply='positive', stage='paid',
                          received='123.45', currency='USD'),
                     dict(touches=1, state='replied', reply='positive', stage='paid',
                          received='1000000', currency='IDR'),
                     dict(touches=1, state='hard_bounce'),
                     dict(touches=1, state='sent', reply='auto'),
                     dict(touches=1, state='replied', track='career', reply='positive',
                          stage='interview'), {})
        career, client = self.cli('report')
        self.assertEqual(career['counts']['stage_interview'], 1)
        self.assertEqual(client['cash'], {'USD': '123.45', 'IDR': '1000000'})
        self.assertEqual(client['positive_per_attempted'], 0.5)
        self.assertEqual(client['counts']['messages'], 5)
        self.assertEqual(client['counts']['human'], 2)

    def test_reject_double_count_and_unpaid_contract(self):
        self.records(dict(touches=1), dict(touches=1, email='TEAM@s0.test'))
        self.assertIn('unique', self.cli('report', error=True))
        self.records(dict(touches=1, stage='won', received='100', currency='USD'))
        self.assertIn('cash', self.cli('report', error=True))


if __name__ == '__main__':
    unittest.main()
