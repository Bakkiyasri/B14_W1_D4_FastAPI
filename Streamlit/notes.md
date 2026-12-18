## Why session_state mattered (st.session_state) 🧠: 

Streamlit re-runs the script whenever a user types or clicks a button, which can reset variables. Using st.session_state keeps the student records saved across reruns so entries stay intact.

## Custom Functions You Defined: ⚙️

`validate_name(name)` : Strips spaces, checks that the name is non-empty and contains only letters and spaces, and returns (is_valid, message).

`validate_mark(mark_text)` : Strips spaces, checks that the mark is non-empty and converts to a float between 0 and 100, returning (is_valid, mark_float_or_none, message).

`get_grade_and_feedback(mark)` : Maps a numeric mark to a letter grade (A–E), comment string, and alert level (success, info, warning, error).

`show_grade_banner(mark, label_prefix)` : Calls get_grade_and_feedback and displays a colored Streamlit banner (st.success, st.info, st.warning, or st.error) with the grade and score.

## Streamlit & Built-In Functions Used: 🤖

`st.set_page_config(...)` : Sets the browser tab title, icon, and wide layout.

`st.title(...)` & `st.subheader(...)` & `st.caption(...)` : Render main headings, section headers, and small helper text.

`st.stop()` : Halts script execution immediately (used when the app is exited).

`st.columns(...)` : Splits the UI into side-by-side layout columns (main left/right panes, buttons, and 3 metric cards).

`st.text_input(...)` : Renders single-line text boxes for student name and marks.

`st.success(...)` , `st.info(...)` , `st.warning(...)` , `st.error(...)` : Display styled status and feedback messages.

`st.button(...)` : Creates clickable "Get your grade" and "Exit" buttons.
sorted(..., key=..., reverse=True): Sorts stored student records from highest to lowest mark.

`pd.DataFrame(...)` : Converts the sorted student list into a pandas DataFrame (df), where .mean(), .max(), and .min() compute class metrics.

`st.dataframe(...)` : Renders the interactive leaderboard table without row indices.

## Pandas

pandas is an open-source Python library built on top of NumPy that provides fast, flexible data structures for data manipulation, cleaning, and analysis
