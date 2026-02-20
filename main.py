import streamlit as st
import PyPDF2
import io
from langchain_ollama import ChatOllama

st.set_page_config(page_title="AI RESUME CRITIQUER", page_icon="📃", layout="centered")

st.title("AI RESUME CRITIQUER")
st.markdown("Upload your Resume and get feedback from our AI")

uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"])
job_role = st.text_input("Enter the role you're targeting (optional)")
analyze = st.button("Analyze Resume")

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

if analyze and uploaded_file:
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("File does not contain any content.")
            st.stop()

        prompt = f"""
        Please analyze this Resume and provide feedback focusing on:

        1. Content Clarity and Impact
        2. Skills Presentation
        3. Experience Description
        4. Specific Improvements for {job_role if job_role else "general job applications"}

        Resume Content:
        {file_content}

        Provide analysis in a clear, structured format with specific recommendations.
        """

        llm = ChatOllama(model="llama3", temperature=0.7)

        response = llm.invoke([
            ("system", "You are an expert resume reviewer with HR and recruitment experience."),
            ("user", prompt)
        ])

        st.markdown("### Analysis Results")
        st.markdown(response.content)

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")