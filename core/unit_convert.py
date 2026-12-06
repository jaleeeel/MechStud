import math
import re
from typing import Any

import streamlit as st
from pint import UnitRegistry
from pint.errors import DimensionalityError, UndefinedUnitError


ureg = UnitRegistry()

UNIT_CATEGORIES: dict[str, tuple[tuple[str, str, str], ...]] = {
    "Length": (
        ("Meter (m)", "meter", "m"),
        ("Kilometer (km)", "kilometer", "km"),
        ("Centimeter (cm)", "centimeter", "cm"),
        ("Millimeter (mm)", "millimeter", "mm"),
        ("Inch (in)", "inch", "in"),
        ("Foot (ft)", "foot", "ft"),
        ("Mile (mi)", "mile", "mi"),
    ),
    "Mass": (
        ("Kilogram (kg)", "kilogram", "kg"),
        ("Gram (g)", "gram", "g"),
        ("Milligram (mg)", "milligram", "mg"),
        ("Metric ton (t)", "metric_ton", "t"),
        ("Pound (lb)", "pound", "lb"),
        ("Ounce (oz)", "ounce", "oz"),
    ),
    "Temperature": (
        ("Celsius (°C)", "degree_Celsius", "°C"),
        ("Fahrenheit (°F)", "degree_Fahrenheit", "°F"),
        ("Kelvin (K)", "kelvin", "K"),
        ("Rankine (°R)", "degree_Rankine", "°R"),
    ),
    "Time": (
        ("Second (s)", "second", "s"),
        ("Millisecond (ms)", "millisecond", "ms"),
        ("Minute (min)", "minute", "min"),
        ("Hour (h)", "hour", "h"),
        ("Day (d)", "day", "d"),
    ),
    "Speed / Velocity": (
        ("Meter per second (m/s)", "meter / second", "m/s"),
        ("Kilometer per hour (km/h)", "kilometer / hour", "km/h"),
        ("Mile per hour (mph)", "mile / hour", "mph"),
        ("Foot per second (ft/s)", "foot / second", "ft/s"),
        ("Knot (kn)", "knot", "kn"),
    ),
    "Acceleration": (
        ("Meter per second squared (m/s²)", "meter / second**2", "m/s²"),
        ("Foot per second squared (ft/s²)", "foot / second**2", "ft/s²"),
        ("Standard gravity (g₀)", "standard_gravity", "g₀"),
    ),
    "Force": (
        ("Newton (N)", "newton", "N"),
        ("Kilonewton (kN)", "kilonewton", "kN"),
        ("Pound-force (lbf)", "pound_force", "lbf"),
        ("Kilogram-force (kgf)", "kilogram_force", "kgf"),
    ),
    "Pressure": (
        ("Pascal (Pa)", "pascal", "Pa"),
        ("Kilopascal (kPa)", "kilopascal", "kPa"),
        ("Megapascal (MPa)", "megapascal", "MPa"),
        ("Bar (bar)", "bar", "bar"),
        ("Atmosphere (atm)", "atmosphere", "atm"),
        ("Pounds per square inch (psi)", "psi", "psi"),
    ),
    "Energy / Work": (
        ("Joule (J)", "joule", "J"),
        ("Kilojoule (kJ)", "kilojoule", "kJ"),
        ("Calorie (cal)", "calorie", "cal"),
        ("Kilocalorie (kcal)", "kilocalorie", "kcal"),
        ("Kilowatt-hour (kWh)", "kilowatt_hour", "kWh"),
        ("British thermal unit (BTU)", "BTU", "BTU"),
    ),
    "Power": (
        ("Watt (W)", "watt", "W"),
        ("Kilowatt (kW)", "kilowatt", "kW"),
        ("Megawatt (MW)", "megawatt", "MW"),
        ("Horsepower (hp)", "horsepower", "hp"),
        ("Metric horsepower (PS)", "metric_horsepower", "PS"),
    ),
    "Area": (
        ("Square meter (m²)", "meter**2", "m²"),
        ("Square kilometer (km²)", "kilometer**2", "km²"),
        ("Square centimeter (cm²)", "centimeter**2", "cm²"),
        ("Square millimeter (mm²)", "millimeter**2", "mm²"),
        ("Square foot (ft²)", "foot**2", "ft²"),
        ("Hectare (ha)", "hectare", "ha"),
        ("Acre (ac)", "acre", "ac"),
    ),
    "Volume": (
        ("Cubic meter (m³)", "meter**3", "m³"),
        ("Liter (L)", "liter", "L"),
        ("Milliliter (mL)", "milliliter", "mL"),
        ("Cubic centimeter (cm³)", "centimeter**3", "cm³"),
        ("US gallon (gal)", "gallon", "gal"),
        ("Imperial gallon (imp gal)", "imperial_gallon", "imp gal"),
        ("Cubic foot (ft³)", "foot**3", "ft³"),
    ),
    "Density": (
        ("Kilogram per cubic meter (kg/m³)", "kilogram / meter**3", "kg/m³"),
        ("Gram per cubic centimeter (g/cm³)", "gram / centimeter**3", "g/cm³"),
        ("Gram per liter (g/L)", "gram / liter", "g/L"),
        ("Pound per cubic foot (lb/ft³)", "pound / foot**3", "lb/ft³"),
    ),
}

CATEGORY_KEY = "unit_converter_category"
VALUE_KEY = "unit_converter_value"
RESULT_KEY = "unit_converter_result"
ERROR_KEY = "unit_converter_error"


def convert_value(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a numeric value between compatible Pint units."""
    quantity = ureg.Quantity(value, ureg.Unit(from_unit))
    return float(quantity.to(to_unit).magnitude)


def format_quantity(value: float, unit: str) -> str:
    if unit == "percent":
        quantity = ureg.Quantity(value * 100, "percent")
    else:
        quantity = ureg.Quantity(value, unit)
    if unit == "dimensionless":
        return f"{quantity.magnitude:.6g} (dimensionless)"
    return f"{quantity.magnitude:.6g} {quantity.units:~P}"


def get_conversion_details(
    value: float,
    from_unit: str,
    to_unit: str,
    from_symbol: str,
    to_symbol: str,
) -> dict[str, Any]:
    """Return a converted value and its linear or affine conversion steps."""
    converted = convert_value(value, from_unit, to_unit)
    offset = convert_value(0, from_unit, to_unit)
    factor = convert_value(1, from_unit, to_unit) - offset
    formula = f"{to_symbol} = {from_symbol} × {factor:.8g}"
    calculation = f"{value:.8g} × {factor:.8g}"
    if not math.isclose(offset, 0.0, abs_tol=1e-12):
        sign = "+" if offset > 0 else "−"
        formula += f" {sign} {abs(offset):.8g}"
        calculation += f" {sign} {abs(offset):.8g}"
    return {
        "value": converted,
        "display": f"{converted:.8g} {to_symbol}",
        "formula": formula,
        "calculation": calculation,
        "from_symbol": from_symbol,
        "to_symbol": to_symbol,
        "input_value": value,
    }


def _category_slug(category: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", category.lower()).strip("_")


def _unit_widget_keys(category: str) -> tuple[str, str]:
    prefix = f"unit_converter_{_category_slug(category)}"
    return f"{prefix}_from", f"{prefix}_to"


def _clear_conversion_result() -> None:
    st.session_state.pop(RESULT_KEY, None)
    st.session_state.pop(ERROR_KEY, None)


def _clear_value() -> None:
    st.session_state[VALUE_KEY] = ""
    _clear_conversion_result()


def _reset_converter() -> None:
    st.session_state[CATEGORY_KEY] = next(iter(UNIT_CATEGORIES))
    st.session_state[VALUE_KEY] = ""
    for category in UNIT_CATEGORIES:
        from_key, to_key = _unit_widget_keys(category)
        st.session_state.pop(from_key, None)
        st.session_state.pop(to_key, None)
    _clear_conversion_result()


def _swap_units(from_key: str, to_key: str) -> None:
    from_unit = st.session_state[from_key]
    st.session_state[from_key] = st.session_state[to_key]
    st.session_state[to_key] = from_unit
    _clear_conversion_result()


def _store_conversion(
    value_text: str,
    category: str,
    from_label: str,
    to_label: str,
) -> None:
    _clear_conversion_result()
    if not value_text.strip():
        st.session_state[ERROR_KEY] = "Enter a numerical value before converting."
        return

    try:
        value = float(value_text)
    except ValueError:
        st.session_state[ERROR_KEY] = "Enter a valid number, such as 12.5 or -3."
        return
    if not math.isfinite(value):
        st.session_state[ERROR_KEY] = "Enter a finite numerical value."
        return

    units = {label: (unit, symbol) for label, unit, symbol in UNIT_CATEGORIES[category]}
    from_unit, from_symbol = units[from_label]
    to_unit, to_symbol = units[to_label]
    try:
        st.session_state[RESULT_KEY] = get_conversion_details(
            value, from_unit, to_unit, from_symbol, to_symbol
        )
    except (DimensionalityError, UndefinedUnitError, ValueError) as error:
        st.session_state[ERROR_KEY] = f"Could not convert these units: {error}"


def render_unit_converter() -> None:
    st.title("Unit Converter")
    st.caption("MechStudy · Engineering Tools · Ready")

    st.subheader("1. Select Conversion Category")
    category = st.selectbox(
        "Conversion type",
        options=list(UNIT_CATEGORIES),
        key=CATEGORY_KEY,
        on_change=_clear_conversion_result,
    )
    from_key, to_key = _unit_widget_keys(category)
    unit_definitions = UNIT_CATEGORIES[category]
    unit_labels = [label for label, _unit, _symbol in unit_definitions]
    unit_map = {label: (unit, symbol) for label, unit, symbol in unit_definitions}

    st.subheader("2. Conversion Settings")
    from_column, swap_column, to_column = st.columns([5, 2, 5], vertical_alignment="bottom")
    from_label = from_column.selectbox(
        "From Unit",
        options=unit_labels,
        key=from_key,
        on_change=_clear_conversion_result,
    )
    swap_column.button(
        "Swap Units",
        key="unit_converter_swap",
        use_container_width=True,
        on_click=_swap_units,
        args=(from_key, to_key),
    )
    to_label = to_column.selectbox(
        "To Unit",
        options=unit_labels,
        index=1,
        key=to_key,
        on_change=_clear_conversion_result,
    )

    value_text = st.text_input(
        "Numerical value",
        key=VALUE_KEY,
        placeholder="Enter value",
        on_change=_clear_conversion_result,
    )
    convert_column, clear_column, reset_column = st.columns(3)
    if convert_column.button(
        "Convert",
        key="unit_converter_convert",
        type="primary",
        use_container_width=True,
    ):
        _store_conversion(value_text, category, from_label, to_label)
    clear_column.button(
        "Clear",
        key="unit_converter_clear",
        use_container_width=True,
        on_click=_clear_value,
    )
    reset_column.button(
        "Reset",
        key="unit_converter_reset",
        use_container_width=True,
        on_click=_reset_converter,
    )

    st.subheader("3. Conversion Result and Solution")
    if st.session_state.get(ERROR_KEY):
        st.error(st.session_state[ERROR_KEY])

    result = st.session_state.get(RESULT_KEY)
    if result:
        st.metric("CONVERTED VALUE", result["display"])
        st.markdown("**Conversion formula**")
        st.code(result["formula"], language=None)
        st.markdown("**Calculation steps**")
        st.markdown(
            f"1. Input: `{result['input_value']:.8g} {result['from_symbol']}`"
        )
        st.markdown(f"2. Apply the conversion: `{result['calculation']}`")
        st.markdown(f"3. Result: **{result['display']}**")
        st.markdown("**Copy Result**")
        st.code(result["display"], language=None)
    else:
        st.caption("Enter a value, choose the units, and select Convert to see the solution.")

