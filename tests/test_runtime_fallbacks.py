import importlib
import os
import sys
import unittest
from unittest import mock


class RuntimeFallbackTests(unittest.TestCase):
    def test_config_import_without_api_key(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            sys.modules.pop("config", None)
            config_module = importlib.import_module("config")
            self.assertIsNone(config_module.client)
            self.assertEqual(config_module.MODEL, "gpt-4o-mini")

    def test_config_import_without_dotenv_dependency(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            sys.modules.pop("config", None)
            sys.modules.pop("dotenv", None)
            sys.modules["dotenv"] = None
            config_module = importlib.import_module("config")
            self.assertIsNone(config_module.client)
            self.assertEqual(config_module.MODEL, "gpt-4o-mini")

    def test_interview_bot_uses_fallback_when_client_is_unavailable(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            sys.modules.pop("config", None)
            sys.modules.pop("interview_bot", None)
            interview_bot = importlib.import_module("interview_bot")
            bot = interview_bot.Conversation(system="test")
            reply = bot.ask("hello")
            self.assertIn("OpenAI", reply)


if __name__ == "__main__":
    unittest.main()
