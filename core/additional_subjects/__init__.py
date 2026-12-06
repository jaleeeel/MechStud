"""Worked-example data for additional mechanical-engineering subjects."""

from .automotive_engineering import EXAMPLES as AUTOMOTIVE_EXAMPLES
from .control_systems import EXAMPLES as CONTROL_EXAMPLES
from .engineering_design import EXAMPLES as DESIGN_EXAMPLES
from .fluid_power import EXAMPLES as FLUID_POWER_EXAMPLES
from .heat_transfer import EXAMPLES as HEAT_TRANSFER_EXAMPLES
from .hvac_refrigeration import EXAMPLES as HVAC_EXAMPLES
from .machine_design import EXAMPLES as MACHINE_DESIGN_EXAMPLES
from .manufacturing import EXAMPLES as MANUFACTURING_EXAMPLES
from .materials_engineering import EXAMPLES as MATERIALS_EXAMPLES
from .mechanical_vibrations import EXAMPLES as VIBRATIONS_EXAMPLES
from .mechatronics import EXAMPLES as MECHATRONICS_EXAMPLES
from .power_plant_energy import EXAMPLES as POWER_PLANT_EXAMPLES

from ._helpers import make_question


SUBJECT_CONTENT = {
    "Heat Transfer": HEAT_TRANSFER_EXAMPLES,
    "Machine Design": MACHINE_DESIGN_EXAMPLES,
    "Manufacturing Processes": MANUFACTURING_EXAMPLES,
    "Mechanical Vibrations": VIBRATIONS_EXAMPLES,
    "Control Systems": CONTROL_EXAMPLES,
    "Materials Engineering": MATERIALS_EXAMPLES,
    "Engineering Design": DESIGN_EXAMPLES,
    "HVAC & Refrigeration": HVAC_EXAMPLES,
    "Automotive Engineering": AUTOMOTIVE_EXAMPLES,
    "Power Plant & Energy Systems": POWER_PLANT_EXAMPLES,
    "Mechatronics": MECHATRONICS_EXAMPLES,
    "Hydraulics & Pneumatics": FLUID_POWER_EXAMPLES,
}

ADDITIONAL_QUESTIONS = [
    make_question(subject, example, identifier)
    for identifier, (subject, example) in enumerate(
        (
            (subject, example)
            for subject, examples in SUBJECT_CONTENT.items()
            for example in examples
        ),
        start=29,
    )
]
