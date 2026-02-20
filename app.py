import streamlit as st
import google.generativeai as genai
import io

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Viral Reel Script Writer",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------
# LOAD GEMINI API
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Gemini API key not found. Add it to secrets.toml")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)

# Use stable text model
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.title("🎬 Viral Reel Script Writer")
st.markdown("Turn boring topics into viral 30-second reels.")

# ----------------------------
# LAYOUT
# ----------------------------
col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 Input Details")

    topic = st.text_input("Enter Topic")

    niche = st.selectbox(
        "Select Niche",
        ["Fitness", "Finance", "Motivation", "Tech", "Education", "Business", "Self-Improvement"]
    )

    tone = st.selectbox(
        "Select Tone",
        ["Funny", "Serious", "Aggressive", "Storytelling", "Inspirational", "Bold"]
    )

    audience = st.selectbox(
        "Target Audience",
        ["Teenagers", "College Students", "Working Professionals", "Entrepreneurs", "Content Creators"]
    )

    duration = st.selectbox(
        "Video Duration",
        ["30 seconds", "45 seconds", "60 seconds"]
    )

    generate_btn = st.button("🚀 Generate Viral Script")

# ----------------------------
# GENERATION
# ----------------------------
if generate_btn:

    if not topic:
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("Crafting viral script..."):

        prompt = f"""
You are an expert viral short-form content creator.

Create a {duration} Instagram Reel script.

Topic: {topic}
Niche: {niche}
Tone: {tone}
Target Audience: {audience}

Structure the output EXACTLY like this:

HOOK:
(1-2 powerful lines that grab attention immediately)

SCRIPT:
(Full spoken script optimized for short-form attention)

CAPTIONS:
(Short on-screen text phrases, line by line)

MUSIC SUGGESTION:
(Type of trending audio that fits the vibe)

HASHTAGS:
(10 relevant hashtags)

CTA:
(Call to action encouraging engagement)
"""

        response = model.generate_content(prompt)
        result = response.text

    with col2:
        st.subheader("🎥 Generated Script")

        st.markdown(result)

        st.download_button(
            label="⬇ Download Script",
            data=result,
            file_name="viral_reel_script.txt",
            mime="text/plain"
        )