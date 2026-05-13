import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

CLIENT = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

st.set_page_config(
    page_title="AI Persona Generator",
    page_icon="🤖",
    layout="centered"
)

st.title("AI Persona Generator")

st.write("Generate unique Personas")

persona_type = st.selectbox(
    "Select Persona Type",
    [
        "Business Enterpreneur",
        "Software Engineer",
        "AI Researcher",
        "Data Scientist",
        "Teacher",
        "Professor",
        "Doctor",
        "Student",
        "Game Developer",
        "Artist",
        "Musician"
    ]
)

tone = st.selectbox(
    "Select Personality Tone",
    [
        "Professional",
        "Friendly",
        "Creative",
        "Humorous",
        "Serious",
        "Motivational"
    ]
)

country = st.selectbox(
    "Select Country of Origin",
    [
        "United States",
        "South Korea",
        "China",
        "Japan",
        "Thailand",
        "india",
        "United Kingdom",
        "Indonesia",
        "UAE",
        "Russia"
    ]
)

skills = st.multiselect(
    "Select Skills",
    [
        "Programming",
        "Animation",
        "Design",
        "AI",
        "Data Analysis",
        "UI/UX",
        "Graphic Design",
        "Project Management",
        "Marketing",
        "Writing",
        "Painting",
        "Music Theory",
        "Instrument Proficiency",
        "Public Speaking",
        "Patient Communication",
        "Empathy"
    ]
)

if st.button("Generate Persona"):
    with st.spinner("Generating Persona..."):
        prompt = f"""
        Generate a detailed Perona.

        Pesona Type: {persona_type}
        Personality Tone: {tone}
        Country of Origin: {country}
        skills: {','.join(skills)}: 
        """

        try:
            response = CLIENT.chat.completions.create(
                model="poolside/laguna-m.1:free",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.9,
                max_tokens=1200
            )

            persona = response.choices[0].message.content

            st.success("Persona Generated Successfully!")
            st.markdown(persona)
        
        except Exception as e:
            st.error(f"Error: {e}")
