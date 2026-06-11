import streamlit as st

st.set_page_config(
    page_title="DeepShieldAI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# HERO SECTION

st.markdown("""
<div style='text-align:center;padding:30px;'>

<h1 style='font-size:60px;color:#38BDF8;'>
🛡️ DeepShieldAI
</h1>

<h3 style='color:#CBD5E1;'>
AI Powered Deepfake Detection Platform
</h3>

<p style='font-size:18px;color:#94A3B8;'>

Detect AI Generated Images • Deepfake Videos • Manipulated Media

</p>

</div>
""", unsafe_allow_html=True)

st.divider()

# METRICS

col1, col2, col3, col4 = st.columns(4)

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

with col3:
    st.metric(
        "Images Trained",
        "100,000"
    )

with col4:
    st.metric(
        "Videos Trained",
        "6,000"
    )

st.divider()

# PROJECT OVERVIEW

st.subheader("🔍 Project Overview")

st.write("""
DeepShieldAI is an advanced deepfake detection system developed to
identify AI-generated images and manipulated videos.

The platform leverages Deep Learning, Computer Vision,
and Explainable AI techniques to improve trust in digital media.
""")

st.divider()

# FEATURES

st.subheader("🚀 Core Features")

col1, col2 = st.columns(2)

with col1:

    st.success("🖼️ Image Deepfake Detection")

    st.success("🎥 Video Deepfake Detection")

    st.success("📊 Analytics Dashboard")

with col2:

    st.success("🎯 Confidence Scoring")

    st.success("🔥 Explainable AI")

    st.success("⚡ Real-Time Inference")

st.divider()

# DATASETS

st.subheader("📂 Datasets")

col1, col2 = st.columns(2)

with col1:

    st.info("""
    CIFAKE Dataset

    • Real Images

    • AI Generated Images

    • 100,000 Samples
    """)

with col2:

    st.info("""
    FaceForensics++

    • Original Videos

    • Deepfakes

    • FaceSwap

    • Face2Face

    • NeuralTextures
    """)

st.divider()

# MODELS

st.subheader("🧠 Deep Learning Models")

col1, col2 = st.columns(2)

with col1:

    st.warning("""
    MobileNetV2

    Image Detection Model
    """)

with col2:

    st.warning("""
    CNN + LSTM

    Video Detection Model
    """)

st.divider()

# SYSTEM STATUS

st.subheader("🟢 System Status")

st.success(
    "All Detection Modules Operational"
)

st.divider()

# FOOTER

st.markdown("""
<div style='text-align:center;
padding:20px;
color:gray;'>

DeepShieldAI © 2026

Developed using Streamlit • TensorFlow • OpenCV

</div>
""", unsafe_allow_html=True)