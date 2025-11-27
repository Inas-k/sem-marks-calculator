# sem_marks_calculator_web.py
# Developed by: Inas Husayn K, CSE (AIML), 2nd Year

import streamlit as st

st.set_page_config(page_title="🎓 Sem Marks Calculator", page_icon="🎓", layout="centered")

st.title("🎓 Sem Marks Calculator")
st.caption("Developed by **Inas Husayn K**  |  CSE (AIML) - 2nd Year")

# --- Course Selection ---
if "course" not in st.session_state:
    st.session_state.course = None
if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = []

# Course selection
if not st.session_state.course:
    st.markdown("### Select Course Type")
    course = st.selectbox("Choose course", ["-- Select --", "Normal Theory (40+60)", "Lab Oriented (50+50)", "Laboratory (60+40)"])
    if course != "-- Select --":
        st.session_state.course = course
        st.session_state.step = 0
        st.session_state.answers = []
        st.rerun()

else:
    # Step-by-step mark entry
    c = st.session_state.course
    step = st.session_state.step
    questions = []

    if "Normal" in c:
        questions = [
            "Enter CAT 1 mark (out of 50):",
            "Enter CAT 2 mark (out of 25):",
            "Enter CAT 3 mark (out of 50):",
            "Enter 5 Assignments Average (out of 10):",
            "Enter External Theory Exam (out of 100):"
        ]
    elif "Lab Oriented" in c:
        questions = [
            "Enter CAT 1 mark (out of 50):",
            "Enter CAT 2 mark (out of 25):",
            "Enter CAT 3 mark (out of 50):",
            "Enter Assignment Average (out of 10):",
            "Enter Lab Cycle 1 (out of 100):",
            "Enter Lab Cycle 2 (out of 100):",
            "Enter Model Lab Exam (out of 100):",
            "Enter External Theory Exam (out of 100):",
            "Enter External Lab Exam (out of 100):"
        ]
    elif "Laboratory" in c:
        questions = [
            "Enter Lab Cycle 1 (out of 100):",
            "Enter Lab Cycle 2 (out of 100):",
            "Enter Lab Cycle 3 (out of 100):",
            "Enter Semester Lab Exam (out of 100):"
        ]

    total_steps = len(questions)

    if step < total_steps:
        st.markdown(f"### Step {step+1} of {total_steps}")
        mark = st.number_input(questions[step], min_value=0.0, max_value=100.0, step=0.5, key=f"q_{step}")
        if st.button("Next ➡️"):
            st.session_state.answers.append(mark)
            st.session_state.step += 1
            st.rerun()

    else:
        # Calculate result
        a = st.session_state.answers
        internal = external = total = 0

        if "Normal" in c:
            cat1, cat2, cat3, at, ext = a
            cat_total = (cat1/50)*16 + (cat2/25)*8 + (cat3/50)*16
            at_total = (at/10)*10
            internal = cat_total + at_total
            external = (ext/100)*60
        elif "Lab Oriented" in c:
            cat1, cat2, cat3, at, c1, c2, model, ext_t, ext_l = a
            cat_total = (cat1/50)*8 + (cat2/25)*4 + (cat3/50)*8
            at_total = (at/10)*5
            lab_internal = ((c1/100)*9.375) + ((c2/100)*9.375) + ((model/100)*6.25)
            internal = cat_total + at_total + lab_internal
            external = (ext_t/100)*25 + (ext_l/100)*25
        else:
            c1, c2, c3, sem = a
            internal = ((c1+c2+c3)/300)*60
            external = (sem/100)*40

        total = internal + external

        st.success(f"✅ {c}")
        st.write(f"**Internal Marks:** {internal:.2f}")
        st.write(f"**External Marks:** {external:.2f}")
        st.write(f"**Total Marks:** {total:.2f} / 100")

        if st.button("🔁 Start Again"):
            st.session_state.course = None
            st.session_state.step = 0
            st.session_state.answers = []
            st.rerun()

