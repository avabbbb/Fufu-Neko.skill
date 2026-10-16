"""Isolated initialization regression tests; no writes to real host homes."""
from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parent / "init_hosts.py"
spec = importlib.util.spec_from_file_location("init_hosts", SOURCE)
init = importlib.util.module_from_spec(spec)
spec.loader.exec_module(init)


class InitializationTests(unittest.TestCase):
    def invoke(self, *args):
        with patch.object(sys, "argv", [str(SOURCE), *map(str, args)]), redirect_stdout(io.StringIO()):
            return init.main()

    def test_toml_preserves_other_sections_and_shadow_keys(self):
        old = 'model = "demo"\n[other]\ndefault_mode_request_user_input = false\n[features] # settings\nother_flag = true\ndefault_mode_request_user_input = false # old\n[next]\nx = 3\n'
        new = init.enable_codex_flag(old)
        expected = tomllib.loads(old)
        expected['features'][init.FLAG] = True
        self.assertEqual(tomllib.loads(new), expected)
        self.assertIn('[features] # settings', new)
        self.assertEqual(init.enable_codex_flag(new), new)

    def test_toml_appends_or_inserts_table(self):
        for old in ['', 'model = "demo"\n', '[features]\nother = false\n[next]\nx = 3\n']:
            with self.subTest(old=old):
                parsed = tomllib.loads(init.enable_codex_flag(old))
                self.assertTrue(parsed['features'][init.FLAG])
                self.assertEqual(parsed.get('next'), tomllib.loads(old).get('next'))

    def test_inline_dotted_and_quoted_tables_are_preserved(self):
        for old in ['features = { other = true }\n', 'features.other = true\n', '["features"]\nother = true\n']:
            with self.subTest(old=old), self.assertRaises(ValueError):
                init.enable_codex_flag(old)
        already = 'features = { default_mode_request_user_input = true }\n'
        self.assertEqual(init.enable_codex_flag(already), already)

    def test_marker_updates_are_scoped_and_idempotent(self):
        old = '# My instructions\nAlways preserve user files.\n'
        block = init.ask_block('codex')
        new = init.upsert_block(old, block)
        self.assertTrue(new.startswith(old))
        self.assertEqual(init.upsert_block(new, block), new)
        with self.assertRaises(ValueError):
            init.upsert_block(old + init.BEGIN, block)

    def test_check_never_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            (home / '.codex').mkdir()
            with patch.object(init, 'flag_support', return_value='supported'):
                self.assertEqual(self.invoke('--home', home, '--host', 'codex', '--check', '--enable-codex-ask'), 0)
            self.assertEqual(list((home / '.codex').iterdir()), [])
            self.assertFalse((home / '.agents').exists())
            self.assertFalse((home / '.fufu-neko').exists())

    def test_apply_backup_idempotence_and_private_exclusion(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            config = home / '.codex' / 'config.toml'
            config.parent.mkdir()
            original = b'model = "demo"\n[features]\nother = false\n'
            config.write_bytes(original)
            instructions = config.parent / 'AGENTS.md'
            instructions.write_text('# Custom\n', encoding='utf-8')
            dest = home / '.agents' / 'skills' / 'fufu-neko'
            dest.mkdir(parents=True)
            (dest / 'personal.txt').write_text('keep', encoding='utf-8')
            with patch.object(init, 'flag_support', return_value='supported'):
                args = ('--home', home, '--host', 'codex', '--apply', '--enable-codex-ask')
                self.assertEqual(self.invoke(*args), 0)
                snapshots = {p: p.read_bytes() for p in home.rglob('*') if p.is_file()}
                self.assertEqual(self.invoke(*args), 0)
            self.assertEqual(snapshots, {p: p.read_bytes() for p in home.rglob('*') if p.is_file()})
            self.assertTrue(tomllib.loads(config.read_text())['features'][init.FLAG])
            self.assertTrue(instructions.read_text().startswith('# Custom\n'))
            self.assertEqual((dest / 'personal.txt').read_text(), 'keep')
            backups = home / '.fufu-neko' / 'backups'
            self.assertTrue(any(p.read_bytes() == original for p in backups.rglob('*') if p.is_file()))
            self.assertEqual({p.name for p in (dest / 'soul').iterdir()}, {'core.md', 'voice.md'})

    def test_unsupported_flag_and_bad_markers_preflight_before_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            with patch.object(init, 'flag_support', return_value='unsupported'):
                self.assertEqual(self.invoke('--home', home, '--host', 'codex', '--apply', '--enable-codex-ask'), 1)
            self.assertEqual(list(home.iterdir()), [])
            instructions = home / 'custom.md'
            instructions.write_text(init.BEGIN, encoding='utf-8')
            self.assertEqual(self.invoke('--home', home, '--host', 'generic', '--skills-dir', home / 'skills', '--instructions', instructions, '--apply'), 1)
            self.assertFalse((home / 'skills').exists())

    def test_unknown_host_paths_are_not_guessed(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            (home / '.workbuddy').mkdir()
            self.assertEqual(self.invoke('--home', home, '--apply'), 0)
            self.assertEqual(list((home / '.workbuddy').iterdir()), [])


if __name__ == '__main__':
    unittest.main()
