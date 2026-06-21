import streamlit as st

st.set_page_config(
    page_title="MentorAI",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 MentorAI")
st.subheader("Intelligent Career & Education Advisor")

# -------------------------
# Memory
# -------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "profile" not in st.session_state:
    st.session_state.profile = {
        "education": None,
        "interest": None,
        "goal": None
    }

if "state" not in st.session_state:
    st.session_state.state = "start"

# Welcome message

if len(st.session_state.messages) == 0:
    welcome = """
Hello! I'm MentorAI.

I help students with:

🎓 Education Planning
💼 Career Guidance
📚 Learning Roadmaps
🚀 Skill Development
🎯 Goal Planning
📄 Resume Advice

Tell me about yourself and I'll guide you.
"""
    st.session_state.messages.append(
        {"role": "assistant", "content": welcome}
    )

# Display messages

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    text = user_input.lower()

    response = ""

    # -------------------------
    # Conversation Engine
    # -------------------------

    if st.session_state.state == "start":

        response = """
I'd like to understand your situation better.

What is your current education level?

• High School
• Undergraduate
• Graduate
• Working Professional
"""
        st.session_state.state = "education"

    elif st.session_state.state == "education":

        st.session_state.profile["education"] = user_input

        response = """
Great.

Which area interests you most?

• Artificial Intelligence
• Software Development
• Data Science
• Cyber Security
• Business
• Entrepreneurship
"""
        st.session_state.state = "interest"

    elif st.session_state.state == "interest":

        st.session_state.profile["interest"] = user_input

        response = """
What is your main goal?

• High Salary
• Remote Work
• Research
• Startup
• Job Security
• Career Growth
"""
        st.session_state.state = "goal"

    elif st.session_state.state == "goal":

        st.session_state.profile["goal"] = user_input

        edu = st.session_state.profile["education"]
        interest = st.session_state.profile["interest"]
        goal = st.session_state.profile["goal"]

        response = f"""
## Personalized Analysis

Education Level:
{edu}

Interest:
{interest}

Goal:
{goal}

### MentorAI Recommendation

Based on your profile, here is my assessment:

If your primary interest is **{interest}**, focus on building strong technical fundamentals and practical projects.

### Recommended Learning Path

1. Core Fundamentals
2. Problem Solving
3. Real Projects
4. Portfolio Development
5. Internship Experience

### Recommended Skills

• Python
• Communication
• Critical Thinking
• Project Building

### Next Step

Would you like help with:

1. Career Planning
2. Learning Roadmap
3. Resume Advice
4. Interview Preparation
"""
        st.session_state.state = "advisor"

    elif st.session_state.state == "advisor":

        if "career" in text:

            response = """
## Career Planning

To build a successful career:

1. Learn in-demand skills
2. Build 3-5 strong projects
3. Create a professional portfolio
4. Network on LinkedIn
5. Apply consistently

A strong portfolio often matters more than certificates.
"""

        elif "roadmap" in text:

            response = """
## Learning Roadmap

Phase 1:
Fundamentals

Phase 2:
Programming & Projects

Phase 3:
Advanced Skills

Phase 4:
Internships

Phase 5:
Job Applications

Target Duration:
6-12 Months
"""

        elif "resume" in text:

            response = """
## Resume Advice

A strong resume should include:

• Professional Summary
• Skills
• Projects
• Education
• Certifications
• Achievements

Focus on measurable achievements rather than responsibilities.
"""

        elif "interview" in text:

            response = """
## Interview Preparation

Technical:
• Core Concepts
• Problem Solving
• Projects

Behavioral:
• Communication
• Leadership
• Teamwork

Practice mock interviews weekly.
"""

        else:

            response = """
I can help with:

• Career Planning
• Learning Roadmaps
• Resume Advice
• Interview Preparation

Please choose one.
"""

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    st.rerun()