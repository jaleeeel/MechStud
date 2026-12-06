import json
from pathlib import Path

import streamlit as st

from core.additional_subjects import SUBJECT_CONTENT
from core.subject_examples import CORE_EXAMPLES
from core.unit_convert import UNIT_CATEGORIES


ROOT = Path(__file__).resolve().parents[1]
CORE_QUIZZES_PATH = ROOT / "data" / "quiz_questions.json"
ADDITIONAL_QUIZZES_PATH = ROOT / "data" / "additional_quiz_questions.json"

CORE_SUBJECT_PAGES = (
    ("Engineering Mechanics", "pages/engineering_mechanics.py", "⚖️"),
    ("Strength of Materials", "pages/strength_of_materials.py", "🔩"),
    ("Thermodynamics", "pages/thermodynamics.py", "🌡️"),
    ("Fluid Mechanics", "pages/fluid_mechanics.py", "💧"),
)
ADDITIONAL_SUBJECT_PAGES = (
    ("Heat Transfer", "pages/heat_transfer.py", "🔥"),
    ("Machine Design", "pages/machine_design.py", "⚙️"),
    ("Manufacturing Processes", "pages/manufacturing_processes.py", "🏭"),
    ("Mechanical Vibrations", "pages/mechanical_vibrations.py", "〰️"),
    ("Control Systems", "pages/control_systems.py", "🎛️"),
    ("Materials Engineering", "pages/materials_engineering.py", "🧱"),
    ("Engineering Design", "pages/engineering_design.py", "📐"),
    ("HVAC & Refrigeration", "pages/hvac_refrigeration.py", "❄️"),
    ("Automotive Engineering", "pages/automotive_engineering.py", "🚗"),
    ("Power Plant & Energy Systems", "pages/power_plant_energy.py", "⚡"),
    ("Mechatronics", "pages/mechatronics.py", "🤖"),
    ("Hydraulics & Pneumatics", "pages/fluid_power.py", "💧"),
)


def _read_question_count(path: Path) -> int:
    with path.open(encoding="utf-8") as question_file:
        questions = json.load(question_file)
    if not isinstance(questions, list):
        raise ValueError(f"Bundled quiz data in {path.name} must be a JSON list.")
    return len(questions)


st.title("Welcome to MechStudy")
st.write(
    "Build your mechanical-engineering knowledge with worked examples, a searchable "
    "formula reference, and interactive problem-solving quizzes."
)

metric_columns = st.columns(4)
metric_columns[0].metric(
    "Subjects", len(CORE_EXAMPLES) + len(SUBJECT_CONTENT)
)
metric_columns[1].metric(
    "Worked examples",
    sum(map(len, CORE_EXAMPLES.values()))
    + sum(map(len, SUBJECT_CONTENT.values())),
)
metric_columns[2].metric(
    "Practice questions",
    _read_question_count(CORE_QUIZZES_PATH)
    + _read_question_count(ADDITIONAL_QUIZZES_PATH),
)
metric_columns[3].metric("Unit categories", len(UNIT_CATEGORIES))

st.divider()
st.header("Core subjects")
st.caption("Study a worked solution, then test your understanding with a quiz.")
core_columns = st.columns(4)
for column, (label, page, icon) in zip(core_columns, CORE_SUBJECT_PAGES):
    with column:
        st.page_link(page, label=label, icon=icon, use_container_width=True)

st.header("More mechanical-engineering subjects")
additional_columns = st.columns(3)
for index, (label, page, icon) in enumerate(ADDITIONAL_SUBJECT_PAGES):
    with additional_columns[index % len(additional_columns)]:
        st.page_link(page, label=label, icon=icon, use_container_width=True)

st.divider()
st.header("Engineering tools")
tool_columns = st.columns(2)
with tool_columns[0].container(border=True):
    st.subheader("Formula reference")
    st.write("Search equations across mechanical-engineering disciplines.")
    st.page_link(
        "pages/formula_reference.py",
        label="Browse formulas",
        icon="📚",
        use_container_width=True,
    )
with tool_columns[1].container(border=True):
    st.subheader("Unit converter")
    st.write("Convert common engineering quantities across 13 unit categories.")
    st.page_link(
        "pages/unit_converter.py",
        label="Open unit converter",
        icon="🔄",
        use_container_width=True,
    )
