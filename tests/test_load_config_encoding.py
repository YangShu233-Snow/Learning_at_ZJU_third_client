import builtins
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.lazy.core.load_config.load_config import BaseConfig


class TestLoadConfigEncoding(unittest.TestCase):
    def test_load_config_utf8_under_gbk_default_encoding(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            cfg = BaseConfig("", "rollcall_site.json")
            cfg.config_parent_dir_path = Path(tmpdir)
            cfg.config_path = Path(tmpdir) / "rollcall_site.json"

            payload = {
                "device_id": "test-device",
                "coordinates": {"西1": [30.302243, 120.085099]},
            }
            cfg.update_config(payload)

            real_open = builtins.open

            def gbk_default_open(file, mode="r", *args, **kwargs):
                if "b" not in mode and "encoding" not in kwargs:
                    kwargs["encoding"] = "gbk"
                return real_open(file, mode, *args, **kwargs)

            with patch("builtins.open", side_effect=gbk_default_open):
                loaded = cfg.load_config()

            self.assertEqual(loaded, payload)


if __name__ == "__main__":
    unittest.main()
