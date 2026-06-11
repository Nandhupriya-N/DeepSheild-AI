import streamlit as st

def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
st.title("🛡️ DeepShieldAI")

st.markdown("""
### AI-Powered Deepfake Detection Platform
""")

st.write("""
DeepShieldAI is an advanced artificial intelligence system developed
to identify AI-generated images and manipulated videos.

The platform leverages deep learning, computer vision, and explainable AI
to improve trust and authenticity in digital media.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Image Accuracy",
        "85.05%"
    )

with col2:

    st.metric(
        "Video Accuracy",
        "83.33%"
    )

st.divider()

st.subheader("Core Features")

st.write("""
✅ Image Deepfake Detection

✅ Video Deepfake Detection

✅ Confidence Scoring

✅ Explainable AI

✅ Analytics Dashboard

✅ Research-Oriented Architecture
""")

st.divider()

st.subheader("Datasets")

st.write("""
📷 CIFAKE

🎥 FaceForensics++
""")

st.divider()

st.caption(
    "DeepShieldAI © 2026 | MCA Research Project"
)
st.divider()

st.caption(
    "Developed using Streamlit, TensorFlow and OpenCV"
)