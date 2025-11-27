# sem_marks_calculator_web.py
# ==========================================================
# 🎓 Student Performance Suite
# Modules: Sem Marks | GPA | CGPA
# Developed by: Inas Husayn K | CSE (AIML) | 2nd Year
# ==========================================================

import streamlit as st
import numpy as np

st.set_page_config(page_title="🎓 Student Performance Suite", page_icon="🎓", layout="centered")

st.title("🎓 Student Performance Suite")
st.caption("Developed by **Inas Husayn K** | CSE (AIML) – 2nd Year")

# Sidebar navigation
module = st.sidebar.radio(
    "📚 Select Module",
    ["Semester Marks Calculator", "GPA Calculator", "CGPA Calculator"]
)

# ==========================================================
# 🎓 1️⃣  SEMESTER MARKS CALCULATOR (guided version)
# ==========================================================
if module == "Semester Marks Calculator":
    if "course" not in st.session_state: st.session_state.course = None
    if "step" not in st.session_state: st.session_state.step = 0
    if "answers" not in st.session_state: st.session_state.answers = []

    if not st.session_state.course:
        st.markdown("### Select Course Type")
        course = st.selectbox("Choose course", ["-- Select --", "Normal Theory (40+60)",
                                                "Lab Oriented (50+50)", "Laboratory (60+40)"])
        if course != "-- Select --":
            st.session_state.course = course
            st.session_state.step = 0
            st.session_state.answers = []
            st.rerun()
    else:
        c = st.session_state.course
        step = st.session_state.step
        questions = []
        if "Normal" in c:
            questions = [
                "Enter CAT 1 (50):", "Enter CAT 2 (25):", "Enter CAT 3 (50):",
                "Enter Assignment Average (10):", "Enter External Theory (100):"
            ]
        elif "Lab Oriented" in c:
            questions = [
                "Enter CAT 1 (50):", "Enter CAT 2 (25):", "Enter CAT 3 (50):",
                "Enter Assignment Average (10):",
                "Enter Lab Cycle 1 (100):", "Enter Lab Cycle 2 (100):",
                "Enter Model Exam (100):", "Enter External Theory (100):", "Enter External Lab (100):"
            ]
        elif "Laboratory" in c:
            questions = ["Enter Cycle 1 (100):", "Enter Cycle 2 (100):",
                         "Enter Cycle 3 (100):", "Enter Semester Lab Exam (100):"]

        total_steps = len(questions)
        if step < total_steps:
            st.markdown(f"### Step {step+1} of {total_steps}")
            mark = st.number_input(questions[step], 0.0, 100.0, step=0.5, key=f"q_{step}")
            if st.button("Next ➡️"):
                st.session_state.answers.append(mark)
                st.session_state.step += 1
                st.rerun()
        else:
            a = st.session_state.answers
            internal = external = total = 0
            if "Normal" in c:
                c1,c2,c3,at,ext = a
                internal = (c1/50)*16 + (c2/25)*8 + (c3/50)*16 + (at/10)*10
                external = (ext/100)*60
            elif "Lab Oriented" in c:
                c1,c2,c3,at,cy1,cy2,model,ext_t,ext_l = a
                cat_total = (c1/50)*8 + (c2/25)*4 + (c3/50)*8
                at_total = (at/10)*5
                lab_int = ((cy1/100)*9.375)+((cy2/100)*9.375)+((model/100)*6.25)
                internal = cat_total+at_total+lab_int
                external = (ext_t/100)*25+(ext_l/100)*25
            else:
                c1,c2,c3,sem = a
                internal = ((c1+c2+c3)/300)*60
                external = (sem/100)*40
            total = internal+external

            st.success(f"{c}")
            st.write(f"**Internal:** {internal:.2f}")
            st.write(f"**External:** {external:.2f}")
            st.write(f"**Total:** {total:.2f} / 100")

            if st.button("🔁 Start Again"):
                for k in ["course","step","answers"]: st.session_state[k]=None
                st.rerun()

# ==========================================================
# 📊 2️⃣  GPA CALCULATOR (Anna University Reg 2023)
# ==========================================================
elif module == "GPA Calculator":
    st.subheader("📊 GPA Calculator (Anna University Regulations 2023)")
    st.write("Enter your subjects below to calculate your GPA based on grade and credits.")

    num_subjects = st.number_input("Number of subjects:", min_value=1, max_value=20, step=1)

    grade_points_map = {
        "O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6, "C": 5, "Arrear": 0
    }

    total_grade_points = 0
    total_credits = 0

    for i in range(1, int(num_subjects)+1):
        st.markdown(f"### Subject {i}")
        grade = st.selectbox(f"Select Grade for Subject {i}", list(grade_points_map.keys()), key=f"g_{i}")
        credits = st.number_input(f"Credits for Subject {i}", min_value=1.0, max_value=10.0, step=0.5, key=f"c_{i}")

        total_grade_points += grade_points_map[grade] * credits
        total_credits += credits

    if st.button("Calculate GPA"):
        if total_credits > 0:
            gpa = total_grade_points / total_credits
            st.success(f"🎯 Your GPA = **{gpa:.2f} / 10**")
        else:
            st.error("Please enter valid credits!")

    st.caption("Formula → GPA = (Σ(Grade Point × Credits)) / (Σ Credits)")

# ==========================================================
# 🧮 3️⃣  CGPA CALCULATOR
# ==========================================================
elif module == "CGPA Calculator":
    st.subheader("🧮 CGPA Calculator")
    st.markdown("Enter all your semester GPA values to calculate CGPA (average of GPAs).")

    gpas = st.text_input("Enter GPA values separated by commas (e.g. 8.5, 7.9, 9.1)")
    if gpas:
        try:
            gpa_list = [float(x.strip()) for x in gpas.split(',') if x.strip()]
            cgpa = np.mean(gpa_list)
            st.success(f"🎓 Your CGPA = **{cgpa:.2f} / 10**")
        except:
            st.error("Please enter valid numbers only – use commas between GPAs.")

    st.caption("Formula → CGPA = ( Sum of All GPA ) / Number of Semesters")
