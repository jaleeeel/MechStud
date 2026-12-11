import re
from typing import Any

import pandas as pd
import streamlit as st
import sympy as sp

from core.db import load_questions
from core.formula_engine import derive_expression, evaluate_expression, format_formula
from core.unit_convert import format_quantity


SUBJECT_EBOOKS = {
    "Automotive Engineering": "https://ftp.idu.ac.id/wp-content/uploads/ebook/tdg/ADVANCED%20ENGINE%20TECHNOLOGY%20AND%20PERFORMANCE/Automotive%20Engineering%20Powertrain,%20Chassis%20System%20and%20Vehicle%20Body.pdf",
    "Engineering Design": "https://www.mechfamily-ju.com/storage/images/files/file_1731443577xeDvd.pdf",
    "Engineering Mechanics": "https://www.scribd.com/document/746631656/Engineering-Mechanics-by-Ferdinand-Singer-2nd-Edition",
    "Fluid Mechanics": "https://www.scribd.com/document/351752334/fluid-mechanics",
    "Heat Transfer": "https://www.scribd.com/presentation/433362007/Heat-Transfer",
    "HVAC & Refrigeration": "https://www.slideshare.net/slideshow/hvac-and-refrigeration-system/157334398",
    "Hydraulics & Pneumatics": "https://www.scribd.com/doc/256761588/Applied-Hydraulics-and-Pneumatics",
    "Machine Design": "https://www.scribd.com/document/336338217/Machine-design",
    "Manufacturing Processes": "https://www.scribd.com/doc/295102323/Manufacturing-Process",
    "Materials Engineering": "https://www.scribd.com/document/379056271/Engineering-Materials",
    "Mechanical Vibrations": "https://www.scribd.com/document/521093916/Mechanical-Vibrations-by-Das-JBK",
    "Power Plant & Energy Systems": "https://www.scribd.com/document/730528867/Topic-1-Introduction-ME-416-1",
    "Strength of Materials": "https://www.scribd.com/document/562531692/Strength-of-Materials",
    "Thermodynamics": "https://www.scribd.com/document/374438736/Thermodynamics-1-by-Hipolito-Sta-Maria-optimized-pdf",
}


def _slug(subject: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", subject.lower()).strip("_")


def _render_ebook(subject: str) -> None:
    ebook_url = SUBJECT_EBOOKS.get(subject)
    if not ebook_url:
        return

    st.subheader("e-Book")
    if ebook_url.lower().endswith(".pdf"):
        st.pdf(ebook_url, height=700)
        st.caption("Reading the PDF directly on this page.")
    else:
        st.info("This reference is hosted by an external document service.")
        st.link_button(
            "Open e-Book",
            ebook_url,
            type="primary",
            use_container_width=True,
        )


def _render_examples(examples: list[dict[str, Any]]) -> None:
    st.subheader("Worked examples")
    for index, example in enumerate(examples, start=1):
        st.markdown(f"**Example {index}.** {example['problem']}")
        with st.expander("View Solution"):
            equation = example["equation"]
            unknown = example["unknown"]
            expression = derive_expression(equation, unknown)
            st.markdown("**Governing formula**")
            st.latex(format_formula(equation))
            st.markdown(f"**Rearrange for {unknown}:**")
            st.latex(sp.latex(sp.Eq(unknown, expression)))

            givens = example["givens"]
            given_text = ", ".join(
                f"{symbol} = {sp.sstr(value) if isinstance(value, sp.Basic) else f'{value:g}'} {unit}"
                for symbol, value, unit in givens
            )
            st.markdown(f"**Given:** {given_text}")
            substitutions = {symbol: value for symbol, value, _unit in givens}
            result = evaluate_expression(expression, substitutions)
            st.markdown("**Substitute and evaluate:**")
            st.latex(
                rf"{sp.latex(unknown)} = {sp.latex(expression.subs(substitutions))}"
                rf" = {sp.latex(result)}"
            )
            st.success(f"Answer: {format_quantity(float(result), example['result_unit'])}")


def _state_keys(subject: str) -> dict[str, str]:
    prefix = f"quiz_{_slug(subject)}"
    return {
        "index": f"{prefix}_index",
        "score": f"{prefix}_score",
        "answered": f"{prefix}_answered",
        "results": f"{prefix}_results",
    }


def _reset_quiz(subject: str, keys: dict[str, str], question_count: int) -> None:
    for index in range(question_count):
        st.session_state.pop(f"{_slug(subject)}_answer_{index}", None)
    st.session_state[keys["index"]] = 0
    st.session_state[keys["score"]] = 0
    st.session_state[keys["answered"]] = {}
    st.session_state[keys["results"]] = False


def _render_results(subject: str, questions: list[dict[str, Any]], keys: dict[str, str]) -> None:
    score = st.session_state[keys["score"]]
    total = len(questions)
    st.subheader("Quiz results")
    st.metric("Final score", f"{score} / {total}")
    chart_data = pd.DataFrame(
        {"Result": ["Correct", "Incorrect"], "Questions": [score, total - score]}
    )
    st.bar_chart(chart_data, x="Result", y="Questions", color="#4472C4")
    if st.button("Retake Quiz", key=f"{_slug(subject)}_retake"):
        _reset_quiz(subject, keys, total)
        st.rerun()


def _render_quiz(subject: str, questions: list[dict[str, Any]]) -> None:
    st.subheader("Problem-solving quiz")
    if not questions:
        st.warning("There are no quiz questions available for this subject.")
        return

    keys = _state_keys(subject)
    if keys["index"] not in st.session_state:
        _reset_quiz(subject, keys, len(questions))
    elif st.session_state[keys["index"]] >= len(questions):
        _reset_quiz(subject, keys, len(questions))

    if st.session_state[keys["results"]]:
        _render_results(subject, questions, keys)
        return

    question_index = st.session_state[keys["index"]]
    question = questions[question_index]
    answered = st.session_state[keys["answered"]]
    st.markdown(f"**Question {question_index + 1} of {len(questions)}**")
    st.write(question["question_text"])

    if question_index in answered:
        selected = answered[question_index]
        correct_option = str(question["correct_option"]).upper()
        if selected == correct_option:
            st.success("Correct!")
        else:
            st.error(f"Incorrect. The correct answer is {correct_option}.")
        st.info(question["explanation"])
        button_label = "View Results" if question_index == len(questions) - 1 else "Next Question"
        if st.button(button_label, key=f"{_slug(subject)}_next_{question_index}"):
            if question_index == len(questions) - 1:
                st.session_state[keys["results"]] = True
            else:
                st.session_state[keys["index"]] = question_index + 1
            st.rerun()
        return

    options = {
        "A": question["option_a"],
        "B": question["option_b"],
        "C": question["option_c"],
        "D": question["option_d"],
    }
    radio_key = f"{_slug(subject)}_answer_{question_index}"
    selected = st.radio(
        "Choose an answer",
        options=list(options),
        format_func=lambda option: f"{option}. {options[option]}",
        key=radio_key,
    )
    if st.button("Submit", key=f"{_slug(subject)}_submit_{question_index}"):
        if selected is None:
            st.warning("Select an answer before submitting.")
            return
        answered[question_index] = selected
        st.session_state[keys["answered"]] = answered
        if selected == str(question["correct_option"]).upper():
            st.session_state[keys["score"]] += 1
        st.rerun()


def render_subject_page(subject: str, examples: list[dict[str, Any]]) -> None:
    st.header(subject)
    _render_ebook(subject)
    st.divider()
    _render_examples(examples)
    st.divider()
    questions, database_message = load_questions(subject)
    if database_message:
        st.error(f"{database_message} Using the bundled quiz questions instead.")
    _render_quiz(subject, questions)
