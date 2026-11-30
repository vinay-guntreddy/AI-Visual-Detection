
import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import os

st.set_page_config(
    page_title="AI Visual Detection",
    page_icon="🤖",
    layout="wide"
)

st.title("AI-Based Visual Object Detection")
st.write("Academic image-based object detection prototype")

MODEL_PATHS = {
    "SULAND": "models/suland_best.pt",
    "AMLID": "models/amlid_best.pt"
}

@st.cache_resource
def load_model(model_path):
    return YOLO(model_path)

model_choice = st.selectbox(
    "Select Model",
    ["SULAND", "AMLID"]
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

confidence = st.slider(
    "Confidence Threshold",
    0.1, 1.0, 0.25
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.subheader("Original Image")
    st.image(image, use_container_width=True)

    if st.button("Run Detection"):

        with st.spinner("Processing image..."):

            model = load_model(MODEL_PATHS[model_choice])
            st.write("Loaded model:", MODEL_PATHS[model_choice])
            st.write("Model classes:", model.names)

            results = model.predict(
                source=np.array(image),
                conf=confidence,
                verbose=False,
                device="cpu"
            )

            result = results[0]

            st.subheader("Detection Results")

            st.image(
                result.plot(),
                channels="BGR",
                use_container_width=True
            )

            if len(result.boxes) > 0:

                st.success(
                    f"{len(result.boxes)} visual detection(s) returned."
                )

                for box in result.boxes:
                    class_id = int(box.cls[0])
                    class_name = model.names[class_id]
                    score = float(box.conf[0])

                    st.write(
                        f"Class: {class_name} | "
                        f"Confidence: {score:.2%}"
                    )

            else:
                st.info("No objects detected by the selected model.")

st.warning(
    "Academic visual recognition prototype only. "
    "Predictions do not confirm that an object is a landmine "
    "or establish whether an area is safe."
)
