import json
from pathlib import Path
from typing import Any

import streamlit as st
from sqlalchemy.exc import OperationalError, SQLAlchemyError
from streamlit.errors import StreamlitAPIException


QUESTION_FIELDS = (
    "id",
    "subject",
    "question_text",
    "option_a",
    "option_b",
    "option_c",
    "option_d",
    "correct_option",
    "explanation",
)
FALLBACK_PATH = Path(__file__).resolve().parent.parent / "data" / "quiz_questions.json"
ADDITIONAL_FALLBACK_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "additional_quiz_questions.json"
)


def _mysql_connection_configured() -> bool:
    connections = st.secrets.get("connections", {})
    mysql_settings = connections.get("mysql", {})
    return bool(mysql_settings.get("url"))


@st.cache_data(ttl=600, show_spinner=False)
def _read_fallback_questions() -> list[dict[str, Any]]:
    questions = []
    for path in (FALLBACK_PATH, ADDITIONAL_FALLBACK_PATH):
        with path.open(encoding="utf-8") as question_file:
            subject_questions = json.load(question_file)
        if not isinstance(subject_questions, list):
            raise ValueError(f"The bundled quiz data in {path.name} must be a JSON list.")
        questions.extend(subject_questions)
    return questions


@st.cache_data(ttl=600, show_spinner=False)
def _read_database_questions(subject: str) -> list[dict[str, Any]]:
    connection = st.connection(
        "mysql",
        type="sql",
        pool_pre_ping=True,
        pool_recycle=1800,
    )
    columns = ", ".join(QUESTION_FIELDS)
    result = connection.query(
        f"SELECT {columns} FROM quiz_questions WHERE subject = :subject ORDER BY id",
        params={"subject": subject},
        ttl=600,
    )
    return result.to_dict(orient="records")


def load_questions(subject: str) -> tuple[list[dict[str, Any]], str | None]:
    """Load a subject quiz from MySQL, with a bundled-data fallback."""
    database_questions = []
    database_message = None
    if _mysql_connection_configured():
        try:
            database_questions = _read_database_questions(subject)
            database_message = f"No MySQL quiz questions were found for {subject}."
        except ModuleNotFoundError as error:
            module_name = error.name or "unknown"
            database_message = (
                f"MySQL driver module '{module_name}' is unavailable. "
                "Install the project dependencies to enable database quizzes."
            )
        except OperationalError as error:
            driver_error = error.orig
            error_args = getattr(driver_error, "args", ())
            error_code = (
                error_args[0]
                if error_args and isinstance(error_args[0], int)
                else None
            )
            recovery_steps = {
                1045: "Check the MySQL username and password in Streamlit secrets.",
                1049: "Check that the configured MySQL database exists.",
                1146: "Create the quiz_questions table by importing data/quiz_seed.sql.",
                2002: "Check that MySQL is running and the configured host and port are reachable.",
                2003: "Check that MySQL is running and the configured host and port are reachable.",
                2006: "MySQL closed the connection. Check that the MySQL service is running.",
                2013: "The connection to MySQL was lost. Check that the MySQL service is running.",
            }
            code_text = f" (MySQL error {error_code})" if error_code is not None else ""
            advice = recovery_steps.get(
                error_code,
                "Check that MySQL is running and the connection settings and quiz table are valid.",
            )
            database_message = f"MySQL query failed{code_text}. {advice}"
        except StreamlitAPIException:
            database_message = (
                "MySQL connection could not be initialized. Check the "
                "[connections.mysql] URL in Streamlit secrets."
            )
        except SQLAlchemyError as error:
            database_message = (
                f"MySQL query failed ({type(error).__name__}). "
                "Check database availability and the quiz_questions table schema."
            )

    try:
        fallback_questions = _read_fallback_questions()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        if database_questions:
            return database_questions, None
        database_status = database_message or "MySQL is not configured."
        return [], f"{database_status} Bundled quiz data could not be loaded: {error}"

    bundled_subject_questions = [
        question for question in fallback_questions if question.get("subject") == subject
    ]
    if database_questions:
        if not bundled_subject_questions or len(database_questions) >= len(
            bundled_subject_questions
        ):
            return database_questions, None
        database_message = (
            f"MySQL has {len(database_questions)} of {len(bundled_subject_questions)} "
            f"bundled questions for {subject}. Refresh the MySQL quiz seed to use the "
            "database questions."
        )
        return bundled_subject_questions, database_message

    return bundled_subject_questions, database_message
