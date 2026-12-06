# MechStudy

MechStudy is a Streamlit learning platform with a default home page, searchable formula reference, worked examples and quizzes for mechanical-engineering subjects, MySQL-backed questions, and a Pint-powered unit converter for 13 engineering categories. Engineering Mechanics, Strength of Materials, Thermodynamics, and Fluid Mechanics each include ten worked examples and ten quiz questions. Twelve additional subjects each include ten worked examples and ten quiz questions. Problem diagrams are disabled throughout the app. When MySQL is unavailable or has incomplete questions, quizzes use the bundled JSON question sets.

## Run locally

1. Install Python 3.10 or later.
2. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Configure `.streamlit/secrets.toml` with a MySQL URL:

   ```toml
   [connections.mysql]
   url = "mysql+pymysql://USER:PASSWORD@HOST:3306/DATABASE"
   ```

   PyMySQL is a pure-Python MySQL driver, so it works on Windows without a C++ build toolchain. Do not commit this file. It is ignored by Git. Load the schema and questions with `data/quiz_seed.sql` in your MySQL database. The seed contains 160 questions.
4. Start the app:

   ```powershell
   streamlit run streamlit_app.py
   ```

5. Run the focused subject-content checks:

   ```powershell
   python -m unittest discover -s tests -v
   ```

## Deploy to Streamlit Community Cloud

1. Push the project to a public GitHub repository.
2. Open [share.streamlit.io](https://share.streamlit.io/) and create an app from that repository.
3. Set the entry file to `streamlit_app.py`.
4. In the app's **Settings → Secrets**, paste the `connections.mysql` TOML configuration above, using your database credentials.
5. Deploy the app.

The database must be reachable from Streamlit Community Cloud. The bundled quiz data still works when no MySQL connection is configured.

## Adding a subject

Subject worked-example data is in `core/subject_examples.py` for the four core subjects and `core/additional_subjects/` for the additional subjects. Create a Python page in `pages/` that calls `render_subject_page` from `core.subject_page`, add the page with `st.Page` in `streamlit_app.py`, and add quiz questions to the bundled JSON data.

## Extending the formula reference

Add formulas to the appropriate discipline in `core/formula_reference.py`, with a display name, LaTeX expression, and a short note describing the formula's use or assumptions. The reference page automatically includes new entries in its discipline selector and search results.

## Updating quiz seed data

Additional-subject quiz questions are generated from each subject's worked examples. After editing quiz data or examples, regenerate the additional fallback JSON and MySQL seed with:

```powershell
python data/export_quiz_assets.py
```

The SQL seed is intended for a fresh or emptied quiz table; importing it more than once adds duplicate rows. If you imported an earlier seed, empty the table before importing the updated seed.
