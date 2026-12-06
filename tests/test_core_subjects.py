import json
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
from sqlalchemy.exc import OperationalError
from streamlit.errors import StreamlitAPIException

from core.additional_subjects import SUBJECT_CONTENT as ADDITIONAL_SUBJECT_CONTENT
from core.db import _read_database_questions, load_questions
from core.formula_engine import derive_expression, evaluate_expression
from core.subject_examples import CORE_EXAMPLES
from core.unit_convert import format_quantity


ROOT = Path(__file__).resolve().parents[1]
SUBJECT_PAGES = {
    "Engineering Mechanics": "engineering_mechanics.py",
    "Strength of Materials": "strength_of_materials.py",
    "Thermodynamics": "thermodynamics.py",
    "Fluid Mechanics": "fluid_mechanics.py",
}
ADDITIONAL_SUBJECT_PAGES = {
    "Heat Transfer": "heat_transfer.py",
    "Machine Design": "machine_design.py",
    "Manufacturing Processes": "manufacturing_processes.py",
    "Mechanical Vibrations": "mechanical_vibrations.py",
    "Control Systems": "control_systems.py",
    "Materials Engineering": "materials_engineering.py",
    "Engineering Design": "engineering_design.py",
    "HVAC & Refrigeration": "hvac_refrigeration.py",
    "Automotive Engineering": "automotive_engineering.py",
    "Power Plant & Energy Systems": "power_plant_energy.py",
    "Mechatronics": "mechatronics.py",
    "Hydraulics & Pneumatics": "fluid_power.py",
}


class CoreSubjectPageTests(unittest.TestCase):
    expanded_core_subjects = {
        "Engineering Mechanics",
        "Strength of Materials",
        "Thermodynamics",
        "Fluid Mechanics",
    }

    def test_mysql_connection_enables_stale_connection_checks(self):
        query_result = type("QueryResult", (), {"to_dict": lambda self, orient: []})()
        connection = type("Connection", (), {"query": lambda *args, **kwargs: query_result})()
        with patch("core.db.st.connection", return_value=connection) as make_connection:
            _read_database_questions.clear()
            self.assertEqual(_read_database_questions("Fluid Mechanics"), [])

        make_connection.assert_called_once_with(
            "mysql",
            type="sql",
            pool_pre_ping=True,
            pool_recycle=1800,
        )

    def test_mysql_connection_error_suggests_checking_host_reachability(self):
        error = OperationalError(
            "SELECT ...",
            {},
            Exception(2003, "Can't connect to MySQL server"),
        )
        with (
            patch("core.db._read_database_questions", side_effect=error),
            patch("core.db._read_fallback_questions", return_value=[]),
        ):
            questions, message = load_questions("Fluid Mechanics")

        self.assertEqual(questions, [])
        self.assertIn("MySQL error 2003", message)
        self.assertIn("configured host and port are reachable", message)

    def test_missing_mysql_configuration_uses_bundled_questions_without_error(self):
        with (
            patch("core.db.st.secrets", {"connections": {}}),
            patch("core.db._read_database_questions") as read_database,
        ):
            questions, message = load_questions("Engineering Mechanics")

        self.assertEqual(len(questions), 10)
        self.assertIsNone(message)
        read_database.assert_not_called()

    def test_streamlit_connection_error_has_cloud_secrets_guidance(self):
        with (
            patch("core.db._mysql_connection_configured", return_value=True),
            patch(
                "core.db._read_database_questions",
                side_effect=StreamlitAPIException("missing connection URL"),
            ),
        ):
            questions, message = load_questions("Engineering Mechanics")

        self.assertEqual(len(questions), 10)
        self.assertIn("[connections.mysql] URL", message)

    def test_missing_mysql_driver_falls_back_with_actionable_message(self):
        with patch(
            "core.db._read_database_questions",
            side_effect=ModuleNotFoundError("missing driver", name="MySQLdb"),
        ):
            questions, message = load_questions("Engineering Mechanics")

        self.assertEqual(len(questions), 10)
        self.assertIn("MySQLdb", message)
        self.assertIn("Install the project dependencies", message)

    def test_incomplete_mysql_quiz_uses_complete_bundled_set(self):
        bundled_questions = json.loads(
            (ROOT / "data" / "quiz_questions.json").read_text(encoding="utf-8")
        )
        subject_questions = [
            question
            for question in bundled_questions
            if question["subject"] == "Engineering Mechanics"
        ]
        with (
            patch("core.db._read_database_questions", return_value=subject_questions[:3]),
            patch("core.db._read_fallback_questions", return_value=bundled_questions),
        ):
            questions, message = load_questions("Engineering Mechanics")

        self.assertEqual(len(questions), 10)
        self.assertIn("MySQL has 3 of 10", message)
        self.assertIn("Refresh the MySQL quiz seed", message)

    def test_quiz_results_chart_renders(self):
        with patch("core.db._read_database_questions", return_value=[]):
            app = AppTest.from_file(
                str(ROOT / "pages" / SUBJECT_PAGES["Fluid Mechanics"]),
                default_timeout=45,
            ).run()
            app.session_state["quiz_fluid_mechanics_results"] = True
            app.session_state["quiz_fluid_mechanics_score"] = 2
            app.run()

        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value, "2 / 10")

    def test_core_subject_examples_are_in_core_data_module(self):
        self.assertEqual(set(CORE_EXAMPLES), set(SUBJECT_PAGES))
        for subject, examples in CORE_EXAMPLES.items():
            with self.subTest(subject=subject):
                self.assertEqual(
                    len(examples),
                    10 if subject in self.expanded_core_subjects else 7,
                )

    def test_core_subject_quiz_question_counts(self):
        questions = json.loads(
            (ROOT / "data" / "quiz_questions.json").read_text(encoding="utf-8")
        )
        for subject in SUBJECT_PAGES:
            with self.subTest(subject=subject):
                subject_questions = [
                    question for question in questions
                    if question["subject"] == subject
                ]
                expected_count = 10 if subject in self.expanded_core_subjects else 7
                self.assertEqual(len(subject_questions), expected_count)
                self.assertTrue(
                    all(question["correct_option"] in "ABCD" for question in subject_questions)
                )

    def test_new_examples_evaluate_to_expected_results_and_have_quiz_items(self):
        expected_results = {
            "Engineering Mechanics": ["480 N", "14 m/s", "40 N"],
            "Strength of Materials": ["39.7887 MPa", "3.94784e+06 N", "2 (dimensionless)"],
            "Thermodynamics": ["750 K", "3 (dimensionless)", "30 kW"],
            "Fluid Mechanics": ["3.18552 m", "6.25 kW", "0.0019419 m³/s"],
        }
        questions = json.loads(
            (ROOT / "data" / "quiz_questions.json").read_text(encoding="utf-8")
        )
        for subject, expected in expected_results.items():
            with self.subTest(subject=subject):
                new_examples = CORE_EXAMPLES[subject][-3:]
                new_questions = [
                    question
                    for question in questions
                    if question["subject"] == subject and question["id"] >= 149
                ]
                self.assertEqual(len(new_questions), 3)
                for example, expected_result in zip(new_examples, expected):
                    expression = derive_expression(
                        example["equation"], example["unknown"]
                    )
                    value = evaluate_expression(
                        expression,
                        {symbol: value for symbol, value, _unit in example["givens"]},
                    )
                    self.assertEqual(
                        format_quantity(float(value), example["result_unit"]),
                        expected_result,
                    )

    def test_each_subject_page_renders_expected_examples_and_quiz(self):
        for subject, page_name in SUBJECT_PAGES.items():
            with self.subTest(subject=subject):
                expected_count = 10 if subject in self.expanded_core_subjects else 7
                with patch("core.db._read_database_questions", return_value=[]):
                    app = AppTest.from_file(
                        str(ROOT / "pages" / page_name), default_timeout=45
                    ).run()
                self.assertFalse(app.exception)
                self.assertEqual(len(app.get("expander")), expected_count)
                self.assertEqual(len(app.radio), 1)
                self.assertIn(
                    f"**Question 1 of {expected_count}**",
                    [element.value for element in app.markdown],
                )
                self.assertEqual(len(app.get("graphviz_chart")), 0)

    def test_additional_subjects_remain_in_core_and_have_ten_quizzes_each(self):
        questions = json.loads(
            (ROOT / "data" / "additional_quiz_questions.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(set(ADDITIONAL_SUBJECT_CONTENT), set(ADDITIONAL_SUBJECT_PAGES))
        self.assertEqual(len(questions), 120)
        for subject, examples in ADDITIONAL_SUBJECT_CONTENT.items():
            with self.subTest(subject=subject):
                self.assertEqual(len(examples), 10)
                self.assertEqual(
                    sum(question["subject"] == subject for question in questions), 10
                )

    def test_additional_pages_render_without_diagrams(self):
        for subject, page_name in ADDITIONAL_SUBJECT_PAGES.items():
            with self.subTest(subject=subject):
                app = AppTest.from_file(
                    str(ROOT / "pages" / page_name), default_timeout=45
                ).run()
                self.assertFalse(app.exception)
                self.assertEqual(len(app.get("expander")), 10)
                self.assertEqual(len(app.radio), 1)
                self.assertIn("**Question 1 of 10**", [element.value for element in app.markdown])
                self.assertEqual(len(app.get("graphviz_chart")), 0)


if __name__ == "__main__":
    unittest.main()
