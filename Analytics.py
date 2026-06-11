import streamlit as st

def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.title("📊 Analytics Dashboard")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Image Accuracy",
        "85.05%"
    )

    st.metric(
        "Precision",
        "85.94%"
    )

with col2:

    st.metric(
        "Video Accuracy",
        "83.33%"
    )

    st.metric(
        "F1 Score",
        "84.87%"
    )

st.divider()

st.subheader("Project Statistics")

st.write("""
Images Processed : 100,000

Videos Processed : 6,000

Image Model : MobileNetV2

Video Model : CNN + LSTM
""")
st.divider()

st.caption(
    "Developed using Streamlit, TensorFlow and OpenCV"
)