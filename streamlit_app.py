import streamlit as st


st.set_page_config(
    page_title="MechStudy",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/formula_reference.py", title="Formula Reference", icon="📚"),
    st.Page("pages/unit_converter.py", title="Unit Converter", icon="🔄"),
    st.Page("pages/automotive_engineering.py", title="Automotive Engineering", icon="🚗"),
    st.Page("pages/control_systems.py", title="Control Systems", icon="🎛️"),
    st.Page("pages/engineering_design.py", title="Engineering Design", icon="📐"),
    st.Page("pages/engineering_mechanics.py", title="Engineering Mechanics", icon="⚖️"),
    st.Page("pages/fluid_mechanics.py", title="Fluid Mechanics", icon="💧"),
    st.Page("pages/heat_transfer.py", title="Heat Transfer", icon="🔥"),
    st.Page("pages/hvac_refrigeration.py", title="HVAC & Refrigeration", icon="❄️"),
    st.Page("pages/fluid_power.py", title="Hydraulics & Pneumatics", icon="💧"),
    st.Page("pages/machine_design.py", title="Machine Design", icon="⚙️"),
    st.Page("pages/manufacturing_processes.py", title="Manufacturing Processes", icon="🏭"),
    st.Page("pages/materials_engineering.py", title="Materials Engineering", icon="🧱"),
    st.Page("pages/mechanical_vibrations.py", title="Mechanical Vibrations", icon="〰️"),
    st.Page("pages/mechatronics.py", title="Mechatronics", icon="🤖"),
    st.Page("pages/power_plant_energy.py", title="Power Plant & Energy Systems", icon="⚡"),
    st.Page("pages/strength_of_materials.py", title="Strength of Materials", icon="🔩"),
    st.Page("pages/thermodynamics.py", title="Thermodynamics", icon="🌡️"),    
]

navigation = st.navigation(pages)
navigation.run()
