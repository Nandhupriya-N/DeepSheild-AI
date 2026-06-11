import streamlit as st

def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load Model

model = load_model(
    "../models/image_model.keras"
)

st.title("🖼️ Image Detection")

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    img = image.load_img(
    uploaded_file,
    target_size=(224, 224)
    )

    st.success(
    "✅ Image uploaded successfully"
    )

    img_array = image.img_to_array(img)

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    img_array = img_array / 255.0

    prediction = model.predict(
        img_array,
        verbose=0
    )[0][0]

    if prediction > 0.5:

        label = "REAL"

        confidence = prediction

    else:

        label = "FAKE"

        confidence = 1 - prediction

    st.divider()

    # Prediction Result

    if label == "FAKE":

        st.error(
            f"🚨 Prediction: {label}"
        )

    else:

        st.success(
            f"✅ Prediction: {label}"
        )

    # Confidence

    st.info(
        f"🎯 Confidence: {confidence:.2%}"
    )

    # Threat Level

    if label == "FAKE":

        if confidence >= 0.90:

            st.error(
                "🔴 Threat Level: HIGH"
            )

        elif confidence >= 0.75:

            st.warning(
                "🟠 Threat Level: MEDIUM"
            )

        else:

            st.info(
                "🟡 Threat Level: LOW"
            )

    else:

        st.success(
            "🟢 Authentic Content Detected"
        )

    # High Confidence Message

    if confidence > 0.80:

        st.warning(
            "⚠️ High Confidence Prediction"
        )

    st.divider()

    # Detailed Report

    st.subheader(
        "Detection Report"
    )

    st.write(
        f"Classification : {label}"
    )

    st.write(
        f"Confidence Score : {confidence:.4f}"
    )

    st.write(
        "Model : MobileNetV2"
    )

    st.write(
        "Dataset : CIFAKE"
    )
st.divider()

st.caption(
    "Developed using Streamlit, TensorFlow and OpenCV"
)