import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


class HomePageTests(unittest.TestCase):
    def test_home_page_is_default_and_shows_overview_and_navigation_links(self):
        app = AppTest.from_file(
            str(ROOT / "streamlit_app.py"), default_timeout=45
        ).run()

        self.assertFalse(app.exception)
        self.assertIn("Welcome to MechStudy", [element.value for element in app.title])
        self.assertEqual(
            [metric.value for metric in app.metric],
            ["16", "160", "160", "13"],
        )
        self.assertEqual(len(app.get("page_link")), 18)


if __name__ == "__main__":
    unittest.main()
