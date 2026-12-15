import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="RuralLearn", page_icon="📚")
st.title("📚 RuralLearn")
st.write("Ask your Science or Maths doubt in Hindi or English.")

student_class = st.selectbox("Class", [6, 7, 8, 9, 10])
subject = st.selectbox("Subject", ["Science", "Maths"])
language = st.radio("Language", ["English", "हिंदी"], horizontal=True)
question = st.text_area("Your question")

if st.button("Get answer"):
    if not question.strip():
        st.warning("Please type your question first.")
    else:
        answer_language = "Hindi" if language == "हिंदी" else "English"
        instruction = (
            f"You are a patient teacher for a Class {student_class} student "
            f"in rural India. The subject is {subject}. Answer in "
            f"{answer_language}, in simple words and short steps, with one "
            "everyday example. Follow the NCERT level. If you are not sure, "
            "say so."
        )
        try:
            client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
            with st.spinner("Thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=question,
                    config=types.GenerateContentConfig(
                        system_instruction=instruction
                    ),
                )
            st.markdown(response.text)
        except Exception as error:
            print(error)
            st.error("Could not get an answer. Please try again in a minute.")
