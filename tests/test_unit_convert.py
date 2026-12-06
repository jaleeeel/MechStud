import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

from core.unit_convert import UNIT_CATEGORIES, convert_value, ureg


ROOT = Path(__file__).resolve().parents[1]


class UnitConverterTests(unittest.TestCase):
    def test_all_category_units_are_dimensionally_compatible(self):
        for category, units in UNIT_CATEGORIES.items():
            with self.subTest(category=category):
                dimensions = {ureg.Unit(unit).dimensionality for _, unit, _ in units}
                self.assertEqual(len(dimensions), 1)

    def test_common_and_temperature_conversions(self):
        self.assertAlmostEqual(convert_value(1, "meter", "millimeter"), 1000)
        self.assertAlmostEqual(convert_value(0, "degree_Celsius", "degree_Fahrenheit"), 32)
        self.assertAlmostEqual(convert_value(-40, "degree_Celsius", "degree_Fahrenheit"), -40)
        self.assertAlmostEqual(convert_value(10, "meter / second", "kilometer / hour"), 36)
        self.assertAlmostEqual(convert_value(1, "bar", "kilopascal"), 100)

    def test_converter_page_converts_temperature_with_steps(self):
        app = AppTest.from_file(
            str(ROOT / "pages" / "unit_converter.py"), default_timeout=45
        ).run()
        app.selectbox(key="unit_converter_category").set_value("Temperature")
        app.run()
        app.text_input(key="unit_converter_value").set_value("25")
        app.button(key="unit_converter_convert").click().run()

        self.assertFalse(app.exception)
        self.assertTrue(any("77 °F" in element.value for element in app.code))
        self.assertTrue(any("°F = °C × 1.8 + 32" in element.value for element in app.code))

    def test_converter_rejects_empty_and_non_finite_values(self):
        app = AppTest.from_file(
            str(ROOT / "pages" / "unit_converter.py"), default_timeout=45
        ).run()
        app.button(key="unit_converter_convert").click().run()
        self.assertIn(
            "Enter a numerical value before converting.",
            [element.value for element in app.error],
        )

        app.text_input(key="unit_converter_value").set_value("inf")
        app.button(key="unit_converter_convert").click().run()
        self.assertIn("Enter a finite numerical value.", [element.value for element in app.error])

    def test_swap_and_reset_update_unit_selection(self):
        app = AppTest.from_file(
            str(ROOT / "pages" / "unit_converter.py"), default_timeout=45
        ).run()
        from_key = "unit_converter_length_from"
        to_key = "unit_converter_length_to"
        initial_from = app.selectbox(key=from_key).value
        initial_to = app.selectbox(key=to_key).value

        app.button(key="unit_converter_swap").click().run()
        self.assertEqual(app.selectbox(key=from_key).value, initial_to)
        self.assertEqual(app.selectbox(key=to_key).value, initial_from)

        app.button(key="unit_converter_reset").click().run()
        self.assertEqual(app.selectbox(key=from_key).value, initial_from)
        self.assertEqual(app.selectbox(key=to_key).value, initial_to)


if __name__ == "__main__":
    unittest.main()
