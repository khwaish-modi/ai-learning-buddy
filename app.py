import streamlit as st

st.set_page_config(page_title="AI Learning Buddy", page_icon="🤖")

st.title("🤖 AI Learning Buddy")
st.subheader("Topic: Introduction to Data Science")

st.write("""
Welcome! I am **DataBuddy**, your AI Learning Buddy.
I can help you understand Data Science through simple explanations,
real-life examples, quizzes, and feedback.
""")

option = st.sidebar.selectbox(
    "Choose an Activity",
    ["Explain Topic", "Real-Life Example", "Take Quiz", "Feedback"]
)

# -------------------------------
# Explain Topic
# -------------------------------
if option == "Explain Topic":
    st.header("📘 What is Data Science?")

    st.write("""
Data Science is the process of collecting, organizing, analyzing,
and interpreting data to discover useful information and make better decisions.

Think of a detective solving a mystery.
A detective collects clues, studies them carefully,
finds patterns, and solves the case.

Similarly, a Data Scientist collects data,
analyzes it, finds meaningful patterns,
and helps businesses make informed decisions.

### Steps in Data Science
1. Collect Data
2. Clean Data
3. Analyze Data
4. Visualize Data
5. Make Predictions
""")

# -------------------------------
# Real Life Example
# -------------------------------
elif option == "Real-Life Example":

    st.header("🌍 Real-Life Example")

    st.success("""
Netflix uses Data Science to recommend movies.

It studies:

• What you watch
• What you like
• What you skip
• How long you watch

Based on this information,
Netflix recommends movies and shows that match your interests.
""")

# -------------------------------
# Quiz
# -------------------------------
elif option == "Take Quiz":

    st.header("📝 Data Science Quiz")

    score = 0

    q1 = st.radio(
        "1. What is the main purpose of Data Science?",
        [
            "Playing Games",
            "Extracting insights from data",
            "Building Hardware",
            "Drawing Pictures"
        ]
    )

    if q1 == "Extracting insights from data":
        score += 1

    q2 = st.radio(
        "2. Which language is commonly used in Data Science?",
        [
            "Python",
            "HTML",
            "CSS",
            "XML"
        ]
    )

    if q2 == "Python":
        score += 1

    q3 = st.radio(
        "3. Which company uses Data Science for recommendations?",
        [
            "Netflix",
            "Calculator",
            "Paint",
            "Camera"
        ]
    )

    if q3 == "Netflix":
        score += 1

    q4 = st.radio(
        "4. Which comes first?",
        [
            "Data Collection",
            "Prediction",
            "Visualization",
            "Deployment"
        ]
    )

    if q4 == "Data Collection":
        score += 1

    q5 = st.radio(
        "5. Why is Data Visualization useful?",
        [
            "Makes data easier to understand",
            "Charges battery",
            "Increases RAM",
            "Deletes files"
        ]
    )

    if q5 == "Makes data easier to understand":
        score += 1

    if st.button("Submit Quiz"):

        st.success(f"Your Score: {score}/5")

        if score == 5:
            st.balloons()
            st.success("Excellent! You have understood the basics very well.")

        elif score >= 3:
            st.info("Good job! Revise a few concepts and you'll do even better.")

        else:
            st.warning("Keep learning! Review the explanation section and try again.")

# -------------------------------
# Feedback
# -------------------------------
else:

    st.header("💬 Feedback")

    st.write("""
Great effort!

Remember:

✔ Data Science is about learning from data.

✔ Python is the most popular programming language in Data Science.

✔ Practice with real datasets.

✔ Keep solving quizzes to improve.

Happy Learning! 😊
""")