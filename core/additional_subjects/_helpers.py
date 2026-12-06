import string

import sympy as sp

from core.unit_convert import format_quantity


def make_example(problem, equation, unknown, givens, result_unit):
    return {
        "problem": problem,
        "equation": equation,
        "unknown": unknown,
        "givens": givens,
        "result_unit": result_unit,
    }


def make_question(subject, example, identifier):
    expression = sp.solve(example["equation"], example["unknown"])[0]
    substitutions = {
        symbol: value
        for symbol, value, _unit in example["givens"]
    }
    result = expression.subs(substitutions).evalf()
    answer = float(result)
    step = max(abs(answer) * 0.1, 1e-8)
    answer_index = identifier % 4
    candidates = [answer + step * offset for offset in (-1, 0, 1, 2)]
    candidates.insert(answer_index, candidates.pop(1))
    unit = example["result_unit"]
    options = [
        format_quantity(value, unit)
        for value in candidates
    ]
    given_text = ", ".join(
        f"{symbol} = {sp.sstr(value) if isinstance(value, sp.Basic) else f'{value:g}'} {given_unit}"
        for symbol, value, given_unit in example["givens"]
    )
    return {
        "id": identifier,
        "subject": subject,
        "question_text": f"{example['problem']} Given: {given_text}",
        **{
            f"option_{letter.lower()}": option
            for letter, option in zip(string.ascii_uppercase[:4], options)
        },
        "correct_option": string.ascii_uppercase[answer_index],
        "explanation": (
            f"Rearrange {sp.latex(example['equation'])} for "
            f"{sp.latex(example['unknown'])}, substitute the given values, "
            f"and evaluate to get {format_quantity(answer, unit)}."
        ),
    }
