
import streamlit as st
from PIL import Image, UnidentifiedImageError
from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="🔬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Manrope:wght@400;600;700&display=swap');

.stApp {
    background: radial-gradient(at 10% 10%, #174b3c, transparent 40%),
                radial-gradient(at 90% 80%, #12483e, transparent 40%),
                #071b18;
    color: #f2faf5;
    font-family: 'Manrope', sans-serif;
}
.block-container {max-width:1100px; padding-top:2rem;}
h1,h2,h3 {font-family:'Outfit',sans-serif; color:#f2faf5;}
.brand {font:800 1.8rem 'Outfit'; color:#4cdda9; margin-bottom:65px;}
.hero {font:700 3.7rem 'Outfit'; line-height:1.1; margin:15px 0;}
.hero span {color:#48dba8;}
.sub {color:#a4beb1; line-height:1.8; margin-bottom:30px;}
.card {
    background:rgba(30,75,62,.48);
    border:1px solid rgba(130,220,180,.2);
    border-radius:20px;
    padding:25px;
    margin:15px 0;
    backdrop-filter:blur(15px);
}
.label {color:#48dba8; font-size:12px; letter-spacing:2px; font-weight:700;}
[data-testid="stFileUploaderDropzone"] {
    background:rgba(8,29,25,.8);
    border:2px dashed #48b98d;
    border-radius:16px;
    padding:25px;
}
[data-testid="stFileUploaderDropzone"] * {color:white !important;}
[data-testid="stFileUploaderDropzone"] button {
    background:#48dba8; color:#071b18 !important; border:0;
}
.result {
    background:rgba(27,75,59,.7);
    border:1px solid #398a6d;
    border-left:6px solid var(--c);
    padding:25px;
    border-radius:18px;
    margin:20px 0;
}
.verdict {font:700 2.2rem 'Outfit'; color:var(--c);}
.bar {height:9px; background:#29443a; border-radius:10px; margin:15px 0;}
.bar div {height:9px; background:var(--c); border-radius:10px;}
[data-testid="stImage"] img {
    border-radius:16px;
    border:1px solid #43836a;
}
[data-testid="stImageCaption"] p {color:#a4beb1;}
hr {border-color:#285044;}
.foot {text-align:center; color:#789b8b; font-size:12px; margin-top:35px;}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="brand">◈ CrackSight <small style="font-size:11px;color:#9bb7aa">
SOLAR INTELLIGENCE</small></div>
<div class="label">AI POWERED SOLAR INSPECTION</div>
<div class="hero">See Beyond<br><span>What Eyes Can See.</span></div>
<div class="sub">Intelligent electroluminescence analysis to identify
hidden solar cell damage through AI-powered detection.</div>
""", unsafe_allow_html=True)

# MODEL
get_model = st.cache_resource(load_model)

# UPLOAD
st.markdown("""
<div class="card">
<div class="label">01 / IMAGE INPUT</div>
<h3>Upload Solar Cell Image</h3>
<p style="color:#a4beb1">Select an EL image to begin inspection.</p>
</div>
""", unsafe_allow_html=True)

file = st.file_uploader(
    "Upload EL image",
    type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"],
    label_visibility="collapsed"
)

if file is None:
    st.markdown("""
    <div class="card">
    <div class="label">HOW IT WORKS</div>
    <h3>Smart Defect Detection</h3>
    <p style="color:#a4beb1">Upload an EL image to receive an AI
    prediction, confidence score and Grad-CAM visualization.</p>
    </div>
    """, unsafe_allow_html=True)
else:
    try:
        image = Image.open(file).convert("RGB")
    except (UnidentifiedImageError, OSError):
        st.error("Unable to read image. Please upload another file.")
        st.stop()

    with st.spinner("Analyzing solar cell..."):
        label, confidence, cam = predict(get_model(), image)

    color, note = (
        ("#f07869", "Signs of damage found. Send this cell for inspection.")
        if label == 1 else
        ("#43d9a0", "The model found no clear damage in this cell.")
    )

    # RESULT
    st.markdown(f"""
    <div class="label">02 / AI DETECTION RESULT</div>
    <div class="result" style="--c:{color}">
        <div class="verdict">{CLASSES[label]}</div>
        <p style="color:#b5cabe">{note}</p>
        <div class="bar"><div style="width:{confidence:.1%}"></div></div>
        <b>Model Confidence: {confidence:.1%}</b>
    </div>
    """, unsafe_allow_html=True)

    # VISUALIZATION
    st.markdown('<div class="label">03 / VISUAL INSPECTION</div>',
                unsafe_allow_html=True)
    st.subheader("Detection Visualization")

    left, right = st.columns(2, gap="large")
    left.image(image, caption="Original EL Image", width="stretch")
    right.image(overlay(image, cam), caption="Grad-CAM Heatmap",
                width="stretch")

    st.caption("Heatmap is approximate and does not outline cracks exactly.")

# FOOTER
st.markdown("""
<hr>
<div class="foot">
CRACKSIGHT · AI-POWERED SOLAR CELL INSPECTION<br><br>
Student Project | Every result should be confirmed by a technician.
</div>
""", unsafe_allow_html=True)
