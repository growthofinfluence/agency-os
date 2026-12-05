"""Unit tests for the configuration loader and the terminal helpers."""

import json
import os
import unittest

from agency_os import config, term
from helpers import TempDir, write


class ConfigTests(unittest.TestCase):
    def test_defaults_without_a_file(self):
        with TempDir() as root:
            self.assertEqual(config.load_config(root), config.DEFAULTS)

    def test_defaults_are_not_shared_between_calls(self):
        with TempDir() as root:
            first = config.load_config(root)
            first["hubs"].append("Extra")
            self.assertNotIn("Extra", config.load_config(root)["hubs"])

    def test_groups_merge_and_other_keys_replace(self):
        with TempDir() as root:
            write(root, config.CONFIG_NAME, json.dumps({
                "hubs": ["Ops"],
                "spinout": {"denylist": ["secret"]},
            }))
            cfg = config.load_config(root)
        self.assertEqual(cfg["hubs"], ["Ops"])
        self.assertEqual(cfg["spinout"]["denylist"], ["secret"])
        self.assertEqual(cfg["spinout"]["replacement"], "[redacted]")

    def test_unknown_key_is_rejected(self):
        with TempDir() as root:
            write(root, config.CONFIG_NAME, json.dumps({"hubz": []}))
            with self.assertRaises(config.ConfigError):
                config.load_config(root)

    def test_broken_json_and_wrong_shape_are_rejected(self):
        with TempDir() as root:
            write(root, config.CONFIG_NAME, "{not json")
            with self.assertRaises(config.ConfigError):
                config.load_config(root)
            write(root, config.CONFIG_NAME, "[]")
            with self.assertRaises(config.ConfigError):
                config.load_config(root)

    def test_name_and_schema_keys_are_allowed(self):
        with TempDir() as root:
            write(root, config.CONFIG_NAME, json.dumps({"name": "Acme", "$schema": "x"}))
            self.assertEqual(config.load_config(root)["hubs"], config.DEFAULTS["hubs"])


class TermTests(unittest.TestCase):
    def setUp(self):
        self.saved = {k: os.environ.get(k) for k in ("NO_COLOR", "FORCE_COLOR")}
        for key in self.saved:
            os.environ.pop(key, None)

    def tearDown(self):
        for key, value in self.saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value

    def test_painter_disabled_returns_plain_text(self):
        self.assertEqual(term.Painter(enabled=False)("hi", "bold"), "hi")

    def test_painter_enabled_wraps_in_escape_codes(self):
        self.assertEqual(term.Painter(enabled=True)("hi", "bold", "red"), "\033[1;31mhi\033[0m")

    def test_no_color_beats_force_color(self):
        os.environ["NO_COLOR"] = "1"
        os.environ["FORCE_COLOR"] = "1"
        self.assertFalse(term.use_color())

    def test_force_color(self):
        os.environ["FORCE_COLOR"] = "1"
        self.assertTrue(term.use_color())

    def test_bar_is_proportional(self):
        self.assertEqual(term.bar(10, 10, width=4), "████")
        self.assertEqual(term.bar(5, 10, width=4), "██")
        self.assertEqual(term.bar(0, 10, width=4), "")
        self.assertEqual(term.bar(3, 0), "")


if __name__ == "__main__":
    unittest.main()
