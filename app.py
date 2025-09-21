import streamlit as st

st.set_page_config(page_title="Resume Relevance Check", page_icon="📄", layout="centered")

st.title("📄 Automated Resume Relevance Check System")
st.write("Demo interface for Job Description & Resume upload")

# JD Upload
st.subheader("Upload Job Description (JD)")
jd_file = st.file_uploader("Choose JD file (PDF/DOCX)", type=["pdf", "docx"])
if st.button("Upload JD"):
    if jd_file:
        jd_details = {
            "company": "Axion Ray",
            "role": "Manufacturing Data Analyst",
            "mission": "Improve quality & safety of products using AI.",
            "tasks": [
                "Understand manufacturing data & add business value",
                "Data exploration, analysis, cleaning automation",
                "Work with data science & product team to generate insights"
            ],
            "requirements": [
                "Bachelor's in Mechanical/Automotive/Production/Manufacturing Engineering",
                "1+ year experience in manufacturing",
                "Collaborative with ML engineers, data scientists & product managers"
            ]
        }
        st.success("JD Uploaded Successfully!")
        st.markdown(f"**Company:** {jd_details['company']}")
        st.markdown(f"**Role:** {jd_details['role']}")
        st.markdown(f"**Mission:** {jd_details['mission']}")
        st.markdown("**Tasks:**")
        for task in jd_details['tasks']:
            st.markdown(f"- {task}")
        st.markdown("**Requirements:**")
        for req in jd_details['requirements']:
            st.markdown(f"- {req}")

# Resume Upload
st.subheader("Upload Resume")
resume_file = st.file_uploader("Choose Resume file (PDF/DOCX)", type=["pdf", "docx"], key="resume")
if st.button("Upload Resume"):
    if resume_file:
        resume_details = {
            "name": "Pavan Kalyan",
            "skills": ["Python", "SQL", "Pandas", "Matplotlib", "Power BI"],
            "score": 87,
            "verdict": "High",
            "missing_skills": ["R Programming"]
        }
        st.success("Resume Uploaded Successfully!")
        st.markdown(f"**Name:** {resume_details['name']}")
        st.markdown(f"**Skills:** {', '.join(resume_details['skills'])}")
        st.markdown(f"**Relevance Score:** {resume_details['score']}")
        verdict_color = "green" if resume_details['verdict']=="High" else "orange" if resume_details['verdict']=="Medium" else "red"
        st.markdown(f"**Verdict:** <span style='color:{verdict_color}'>{resume_details['verdict']}</span>", unsafe_allow_html=True)
        st.markdown(f"**Missing Skills:** {', '.join(resume_details['missing_skills'])}")
