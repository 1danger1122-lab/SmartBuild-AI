
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# App Configuration
st.set_page_config(
    page_title="SmartBuild AI",
    page_icon="🏗️",
    layout="wide"
)

# Groq API Configuration
api_key = os.getenv("GROQ_API_KEY")

MODEL_NAME = "llama-3.3-70b-versatile"

st.title("🏗️ SmartBuild AI")
st.subheader("Your Intelligent Construction & Engineering Assistant")

st.markdown("""
Get AI-powered assistance for construction planning,
civil engineering, cost estimation, building materials,
BOQ preparation and project management.
""")

if not api_key:
    st.error("Groq API key not found. Please configure GROQ_API_KEY.")
    st.stop()

client = Groq(api_key=api_key)

# Sidebar
st.sidebar.title("⚙️ Project Settings")

task = st.sidebar.selectbox(
    "Select Construction Service",
    [
        "General Construction Guidance",
        "Building Planning",
        "Cost Estimation",
        "BOQ Preparation",
        "Material Selection",
        "Civil Engineering",
        "Project Management",
        "Construction Safety"
    ]
)

level = st.sidebar.selectbox(
    "Explanation Level",
    ["Beginner", "Intermediate", "Professional"]
)

# User Input
st.subheader("🤖 Ask SmartBuild AI")

user_question = st.text_area(
    "Enter your construction question:",
    placeholder="Example: Estimate the cost of constructing a 5 Marla house..."
)

if st.button("Generate Answer", type="primary"):
    if not user_question.strip():
        st.warning("Please enter your question first.")
    else:
        system_prompt = f"""
        You are SmartBuild AI, an expert construction and
        civil engineering assistant.

        Selected Service: {task}
        Explanation Level: {level}

        Provide:
        1. Clear and professional explanations.
        2. Step-by-step guidance.
        3. Practical construction recommendations.
        4. Tables when useful.
        5. Cost estimates with assumptions and currency.
        6. Safety warnings where necessary.

        Never invent exact structural safety calculations.
        Recommend a qualified engineer for structural approval.
        """

        try:
            with st.spinner("SmartBuild AI is preparing your answer..."):
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_question}
                    ],
                    temperature=0.5,
                    max_tokens=3000
                )

                answer = response.choices[0].message.content

            st.success("Answer Generated Successfully!")
            st.markdown(answer)

        except Exception as e:
            st.error(f"Groq API Error: {str(e)}")

# Footer
st.divider()
st.caption("SmartBuild AI | Powered by Groq & Streamlit")
