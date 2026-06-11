import streamlit as st

def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.title("ℹ️ About Model")

st.header("DeepShieldAI")

st.write("""
DeepShieldAI is a deepfake detection platform developed for identifying
AI-generated images and manipulated videos.
""")

st.subheader("Datasets")

st.write("""
CIFAKE

- Real Images
- AI Generated Images

FaceForensics++

- Original Videos
- Deepfakes
- Face2Face
- FaceSwap
- FaceShifter
- NeuralTextures
""")
st.divider()

st.caption(
    "Developed using Streamlit, TensorFlow and OpenCV"
)

st.subheader("Deep Learning Models")

st.write("""
Image Model:
MobileNetV2

Video Model:
CNN + LSTM
""")

st.subheader("Performance")

st.write("""
Image Accuracy : 85.05%

Video Accuracy : 83.33%
""")

st.subheader("Explainable AI")

st.write("""
Heatmaps

Grad-CAM Visualization

Fake Region Highlighting
""")