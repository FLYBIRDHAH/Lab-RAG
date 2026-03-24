import unittest

from main import build_launch_command


class MainLauncherTests(unittest.TestCase):
    def test_streamlit_command(self):
        cmd = build_launch_command("streamlit", "127.0.0.1", 8501, debug=False)
        self.assertEqual(cmd[0], "streamlit")
        self.assertIn("ui_streamlit.py", cmd[2])
        self.assertIn("--server.port", cmd)
        self.assertIn("8501", cmd)

    def test_chainlit_command(self):
        cmd = build_launch_command("chainlit", "0.0.0.0", 8001, debug=True)
        self.assertEqual(cmd[0], "chainlit")
        self.assertIn("ui_chainlit.py", cmd[2])
        self.assertIn("--host", cmd)
        self.assertIn("--port", cmd)
        self.assertNotIn("--headless", cmd)

    def test_invalid_engine_raises(self):
        with self.assertRaises(ValueError):
            build_launch_command("invalid", "0.0.0.0", 8001, debug=False)


if __name__ == "__main__":
    unittest.main()
