import streamlit as st

from core.formula_reference import FORMULAS


st.header("Mechanical Engineering Formula Reference")
st.write(
    "Browse a broad reference of commonly used formulas across core mechanical "
    "engineering disciplines. Check each formula's assumptions before applying it."
)

categories = ["All disciplines", *FORMULAS.keys()]
selected_category = st.selectbox("Discipline", categories)
search = st.text_input("Search formulas", placeholder="For example: stress, Bernoulli, efficiency")
query = search.strip().casefold()

visible_count = 0
for category, formulas in FORMULAS.items():
    if selected_category != "All disciplines" and category != selected_category:
        continue

    matching_formulas = [
        formula
        for formula in formulas
        if not query
        or query in formula["name"].casefold()
        or query in formula["description"].casefold()
        or query in formula["latex"].casefold()
    ]
    if not matching_formulas:
        continue

    st.subheader(category)
    visible_count += len(matching_formulas)
    for formula in matching_formulas:
        with st.expander(formula["name"]):
            st.latex(formula["latex"])
            st.caption(formula["description"])

if not visible_count:
    st.info("No formulas matched your search. Try another term or select a different discipline.")
else:
    st.caption(f"Showing {visible_count} formula(s).")
