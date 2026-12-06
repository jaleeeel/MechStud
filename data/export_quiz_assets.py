import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

QUESTIONS_PATH = ROOT / "data" / "quiz_questions.json"
ADDITIONAL_QUESTIONS_PATH = ROOT / "data" / "additional_quiz_questions.json"
SEED_PATH = ROOT / "data" / "quiz_seed.sql"

from core.additional_subjects import ADDITIONAL_QUESTIONS


def _sql_string(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def export_assets() -> None:
    questions = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    if not isinstance(questions, list):
        raise ValueError("The bundled quiz data must be a JSON list.")
    ADDITIONAL_QUESTIONS_PATH.write_text(
        json.dumps(ADDITIONAL_QUESTIONS, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    questions.extend(ADDITIONAL_QUESTIONS)

    seed_lines = [
        "CREATE TABLE IF NOT EXISTS quiz_questions (",
        "    id INT AUTO_INCREMENT PRIMARY KEY,",
        "    subject VARCHAR(100) NOT NULL,",
        "    question_text TEXT NOT NULL,",
        "    option_a TEXT NOT NULL,",
        "    option_b TEXT NOT NULL,",
        "    option_c TEXT NOT NULL,",
        "    option_d TEXT NOT NULL,",
        "    correct_option CHAR(1) NOT NULL,",
        "    explanation TEXT NOT NULL,",
        "    INDEX idx_quiz_subject (subject)",
        ");",
        "",
        "INSERT INTO quiz_questions",
        "    (subject, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)",
        "VALUES",
    ]
    rows = []
    for question in questions:
        values = (
            question["subject"],
            question["question_text"],
            question["option_a"],
            question["option_b"],
            question["option_c"],
            question["option_d"],
            question["correct_option"],
            question["explanation"],
        )
        rows.append("    (" + ", ".join(_sql_string(value) for value in values) + ")")
    seed_lines.append(",\n".join(rows) + ";")
    SEED_PATH.write_text("\n".join(seed_lines) + "\n", encoding="utf-8")
    print(
        f"Exported {len(ADDITIONAL_QUESTIONS)} additional quiz questions; "
        f"seed contains {len(questions)} questions."
    )


if __name__ == "__main__":
    export_assets()
