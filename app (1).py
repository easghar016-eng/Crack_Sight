import streamlit as st
from PIL import Image, UnidentifiedImageError

from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="☀️")

get_model = st.cache_resource(load_model)

st.title("☀️ CrackSight")
st.write("Upload an electroluminescence (EL) image of **one solar cell** "
         "to check whether it is good or defective.")

file = st.file_uploader("Cell image", type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"])

if file is None:
    st.info("Choose an EL image to start. Normal phone photos will not give "
            "meaningful results.")
    st.stop()

try:
    image = Image.open(file).convert("RGB")
except (UnidentifiedImageError, OSError):
    st.error("This file could not be read as an image. Try another PNG or JPG.")
    st.stop()

with st.spinner("Checking the cell..."):
    label, confidence, cam = predict(get_model(), image)

if label == 1:
    st.error(f"### {CLASSES[label]}")
else:
    st.success(f"### {CLASSES[label]}")
st.metric("Confidence", f"{confidence:.1%}")

left, right = st.columns(2)
left.image(image, caption="Your image", width="stretch")
right.image(overlay(image, cam),
            caption=f"Areas that pushed the model towards “{CLASSES[label]}”",
            width="stretch")

st.caption("The heatmap is approximate and does not outline cracks exactly. "
           "A technician should confirm the result.")
