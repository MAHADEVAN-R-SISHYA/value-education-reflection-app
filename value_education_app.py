import streamlit as st
from collections import Counter
from textblob import TextBlob

st.set_page_config(page_title="Value Education Reflection – Class XI", layout="wide")

# ----------------------
# App Header
# ----------------------
# ----------------------
# School Branding
# ----------------------
col1, col2 = st.columns([1, 6])
with col1:
    st.image("school_logo.png", width=120)
with col2:
    st.markdown("## **SISHYA SCHOOL, HOSUR**")
    st.markdown("### 🌱 Value Education Reflection App – Class XI")
st.subheader("Think • Reflect • Respond")
st.markdown("*Building values through reflection, empathy, and ethical reasoning* 🚀")
st.markdown("**School Use | Safe • Non-judgmental • Reflective**")

# ----------------------
# Value-based Scenarios
# ----------------------
scenarios = {
    "Integrity": "You discover that a close friend has shared exam questions before the test. The teacher is unaware.",
    "Empathy": "A classmate is repeatedly mocked for poor English skills during group activities.",
    "Responsibility": "You were assigned as a group leader, but some members are not contributing and the deadline is near.",
    "Respect": "During a class discussion, a student’s opinion is laughed at by others.",
    "Honesty": "You notice a minor error in your favour while marks are being entered. No one else has noticed it."
}

# ----------------------
# Session Storage
# ----------------------
if "responses" not in st.session_state:
    st.session_state.responses = []

# ----------------------
# Mode Selection
# ----------------------
mode = st.sidebar.radio("Select Mode", ["Student Reflection", "Teacher Dashboard"])

# ======================
# STUDENT MODE
# ======================
if mode == "Student Reflection":
    st.header("🧠 Student Reflection Space")

    student_name = st.text_input("Enter your Name (optional)")
    value = st.selectbox("Select a Value", list(scenarios.keys()))

    st.info(f"📘 Scenario: {scenarios[value]}")

    response = st.text_area(
        "Reflect and respond (There is no right or wrong answer):",
        height=200,
        placeholder="What would you do? Why do you feel that way?"
    )

    if st.button("Submit Reflection"):
        if response.strip() == "":
            st.warning("Please write your reflection before submitting.")
        else:
            analysis = TextBlob(response).sentiment
            st.session_state.responses.append({
                "name": student_name if student_name else "Anonymous",
                "value": value,
                "response": response,
                "polarity": analysis.polarity,
                "subjectivity": analysis.subjectivity
            })
            st.success("Thank you for reflecting. Your thoughts matter 🌼")

# ======================
# TEACHER DASHBOARD
# ======================
if mode == "Teacher Dashboard":
    st.header("📊 Teacher Reflection Dashboard")

    if len(st.session_state.responses) == 0:
        st.info("No reflections submitted yet.")
    else:
        total = len(st.session_state.responses)
        st.metric("Total Reflections", total)

        # Value Distribution
        values = [r["value"] for r in st.session_state.responses]
        value_count = Counter(values)

        st.subheader("📌 Value-wise Participation")
        st.bar_chart(value_count)

        # Sentiment Overview
        polarities = [r["polarity"] for r in st.session_state.responses]
        avg_polarity = sum(polarities) / len(polarities)

        st.subheader("💬 Emotional Tone Overview")
        st.write(f"**Average Emotional Polarity:** {round(avg_polarity, 2)}")

        if avg_polarity > 0.2:
            st.success("Overall reflections show a positive and constructive mindset.")
        elif avg_polarity < -0.2:
            st.warning("Some reflections show emotional concern. A guided discussion may help.")
        else:
            st.info("Reflections are neutral and thoughtful.")

        # Common Themes (Simple Keyword Extraction)
        all_words = " ".join([r["response"] for r in st.session_state.responses]).lower().split()
        common_words = Counter(all_words).most_common(10)

        st.subheader("🔍 Commonly Used Words")
        st.write(common_words)

        # Sample Reflections
        st.subheader("📝 Sample Student Reflections")
        for r in st.session_state.responses[:5]:
            st.markdown(f"**{r['name']} ({r['value']})**")
            st.write(r["response"])
            st.markdown("---")

# ----------------------
# Footer
# ----------------------
st.markdown("---")
st.caption("Designed for Class XI | Value Education & SEL Integration")
