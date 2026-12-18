import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Manager", page_icon="🎓", layout="wide")


def validate_name(name: str) -> tuple[bool, str]:
    cleaned = name.strip()
    if not cleaned:
        return False, "Name cannot be empty. Enter letters and spaces only."
    if not all(char.isalpha() or char.isspace() for char in cleaned):
        return False, "Invalid name: numbers or special characters are not allowed."
    return True, f"Locked in 🚀: {cleaned.title()}"


def validate_mark(mark_text: str) -> tuple[bool, float | None, str]:
    cleaned = mark_text.strip()
    if not cleaned:
        return False, None, "Mark cannot be blank. Enter a number between 0 and 100."
    try:
        mark = float(cleaned)
    except ValueError:
        return False, None, "Invalid mark: please enter a valid numeric value."
    if not (0 <= mark <= 100):
        return False, None, "Invalid mark: mark must be between 0 and 100."
    return True, mark, f"Mark: {mark:g}/100 is recorded"


def get_grade_and_feedback(mark: float) -> tuple[str, str, str]:
    if mark > 100:
        return " ", "Enter valid mark", "error"
    elif mark >= 90:
        return "A", "💃🕺Rakita Rakita Rakita", "success"
    elif mark >= 70:
        return "B", "🔥 Fire uh fire uh", "info"
    elif mark >= 50:
        return "C", "👏All is well", "info"
    elif mark >= 40:
        return "D", "💪Ethir neechaladi", "warning"
    else:
        return "E", "🐚 Oothungada sangu", "error"


def show_grade_banner(mark: float, label_prefix: str = "Grade") -> None:
    grade, comment, level = get_grade_and_feedback(mark)
    text = f"**{label_prefix}: {grade}** ({mark:g}/100) — {comment}"
    if level == "success":
        st.success(text)
    elif level == "info":
        st.info(text)
    elif level == "warning":
        st.warning(text)
    else:
        st.error(text)


st.title("🎓 Student Grade Manager")
st.subheader("Records persist and rank automatically")

if "students" not in st.session_state:
    st.session_state["students"] = []
if "show_manager" not in st.session_state:
    st.session_state["show_manager"] = False

if st.session_state.get("app_exited", False):
    st.warning("Application exited. Refresh the browser page to start again.")
    st.stop()

col_left, col_right = st.columns([1, 1.3], gap="large")

with col_left:
    st.subheader("1. Enter Student Details")

    raw_name = st.text_input("Student name", placeholder="e.g., Priya Nair")
    is_name_valid, name_message = validate_name(raw_name)

    if not raw_name.strip():
        st.info(name_message)
    elif is_name_valid:
        st.success(name_message)
    else:
        st.error(name_message)

    raw_mark = st.text_input("Marks (0 - 100)", placeholder="e.g., 85.5")
    is_mark_valid, mark, mark_message = validate_mark(raw_mark)

    if not raw_mark.strip():
        st.info(mark_message)
    elif is_mark_valid:
        st.success(mark_message)
    else:
        st.error(mark_message)

    # Live preview after getting slider input
    # show_grade_banner(mark, label_prefix="Preview Grade")

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        get_grade_clicked = st.button(
            "Get your grade", type="primary", use_container_width=True
        )
    with btn_col2:
        exit_clicked = st.button("Exit", use_container_width=True)

    if exit_clicked:
        st.session_state["app_exited"] = True
        st.info("Exiting Student Grade Manager. Goodbye!")
        st.stop()

    if get_grade_clicked:
        if not is_name_valid:
            st.error("Cannot record student: fix the student name error first.")
        elif not is_mark_valid or mark is None:
            st.error("Invalid mark: Marks must be a valid number between 0 and 100.")
        else:
            show_grade_banner(mark, label_prefix="Calculated Grade")
            grade, comment, _ = get_grade_and_feedback(mark)
            st.session_state["students"].append(
                {
                    "name": raw_name.strip().upper(),
                    "mark": float(mark),
                    "grade": grade,
                    "comments": comment,
                }
            )
            st.success(f"Saved {raw_name.strip().upper()} and updated rankings.")


with col_right:
    st.subheader("2. Class Summary & Ranked Leaderboard")
    st.caption("Sorted from highest to lowest mark.")

    students = st.session_state["students"]
    if not students:
        st.info(
            "No student records added yet. Enter a name and mark, then click **Get your grade**."
        )
    else:
        ranked_students = sorted(students, key=lambda item: item["mark"], reverse=True)
        df = pd.DataFrame(ranked_students)[["name", "mark", "grade", "comments"]]

        m1, m2, m3 = st.columns(3)
        m1.metric("Class Average", f"{df['mark'].mean():.2f}")
        m2.metric("Highest Mark", f"{df['mark'].max():.2f}")
        m3.metric("Lowest Mark", f"{df['mark'].min():.2f}")
        st.dataframe(df, use_container_width=True, hide_index=True)
