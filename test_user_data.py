import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from utils import user_data


class TestUserDataDirectory(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        user_data._user_data_directory = None
        self.addCleanup(setattr, user_data, "_user_data_directory", None)
        self.app_data = os.path.join(self.temp_dir.name, "appdata")
        self.selected = os.path.join(self.temp_dir.name, "OptiFlowData")
        self.environment = patch.dict(os.environ, {"LOCALAPPDATA": self.app_data})
        self.environment.start()
        self.addCleanup(self.environment.stop)

    def test_prompts_once_and_persists_selected_directory(self):
        with patch.object(user_data.filedialog, "askdirectory", return_value=self.selected) as picker:
            self.assertTrue(user_data.initialize_user_data_directory(None))
            self.assertTrue(user_data.initialize_user_data_directory(None))

        picker.assert_called_once()
        self.assertTrue(os.path.isdir(os.path.join(self.selected, "screenshots", "accidents")))
        self.assertTrue(os.path.isdir(os.path.join(self.selected, "screenshots", "violations")))
        with open(user_data._config_file_path(), encoding="utf-8") as config_file:
            self.assertEqual(json.load(config_file), {"directory": self.selected})

    def test_cancel_does_not_configure_a_directory(self):
        with patch.object(user_data.filedialog, "askdirectory", return_value=""):
            self.assertFalse(user_data.initialize_user_data_directory(None))

        self.assertIsNone(user_data._user_data_directory)
        self.assertFalse(os.path.exists(user_data._config_file_path()))

    def test_data_path_creates_parent_directories(self):
        user_data._user_data_directory = self.selected

        path = user_data.get_user_data_path("screenshots", "accidents", "event.jpg")

        self.assertEqual(path, os.path.join(self.selected, "screenshots", "accidents", "event.jpg"))
        self.assertTrue(os.path.isdir(os.path.dirname(path)))


if __name__ == "__main__":
    unittest.main()
