import os
import unittest

from agency_os.fix import HEADING, fix_mocs
from agency_os.lint import lint
from agency_os.vault import Vault

from helpers import FIXTURES, TempDir, copy_tree, run_cli

BROKEN = os.path.join(FIXTURES, "broken-vault")


def moc_findings(path):
    return {f.note for f in lint(Vault(path)).findings if f.check == "moc"}


class FixMocsTest(unittest.TestCase):
    def test_adds_missing_members_once(self):
        with TempDir() as d:
            vault_path = copy_tree(BROKEN, os.path.join(d, "v"))
            before = moc_findings(vault_path)
            self.assertIn("02 - Clients/Client B.md", before)
            added = fix_mocs(Vault(vault_path))
            self.assertEqual({rel for _, rel in added}, before)
            self.assertEqual(moc_findings(vault_path), set())
            moc_rel = dict((rel, moc) for moc, rel in added)["02 - Clients/Client B.md"]
            with open(os.path.join(vault_path, *moc_rel.split("/")), encoding="utf-8") as fh:
                text = fh.read()
            self.assertEqual(text.count(HEADING), 1)
            self.assertIn("- [[Client B]]", text)
            self.assertEqual(fix_mocs(Vault(vault_path)), [], "a second run must add nothing")

    def test_cli_fix_then_lint(self):
        with TempDir() as d:
            vault_path = copy_tree(BROKEN, os.path.join(d, "v"))
            code, out, err = run_cli("lint", vault_path, "--fix")
            self.assertIn("fixed  02 - Clients/Client B.md", err)
            self.assertNotIn(" moc ", out)
            self.assertEqual(code, 1, "the other planted errors still fail the run")

    def test_fixture_untouched_without_flag(self):
        with TempDir() as d:
            vault_path = copy_tree(BROKEN, os.path.join(d, "v"))
            run_cli("lint", vault_path)
            self.assertTrue(moc_findings(vault_path))


if __name__ == "__main__":
    unittest.main()
