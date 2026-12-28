
import streamlit as st
from PIL import Image, UnidentifiedImageError
from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="🔬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Manrope:wght@400;600;700&display=swap');

:root {
    --green:#37d6a0;
    --mint:#a0f0ce;
    --gold:#e9c46a;
    --white:#f3faf6;
    --muted:#9bb7aa;
}

.stApp {
    background:
    radial-gradient(ellipse at 15% 10%,rgba(34,117,91,.35),transparent 40%),
    radial-gradient(ellipse at 90% 65%,rgba(23,106,94,.24),transparent 40%),
    linear-gradient(135deg,#071b18,#0b2521 55%,#071a19);
    color:var(--white);
    font-family:'Manrope',sans-serif;
}

header[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1100px;padding-top:4.5rem;padding-bottom:3rem;}

h1,h2,h3 {font-family:'Outfit',sans-serif;color:var(--white);}

.brand {
    font:800 1.8rem 'Outfit';
    color:white;
    margin-bottom:18px;
}

.brand-logo {
    display:inline-block;
    background:linear-gradient(145deg,#39d9a3,#11765c);
    padding:9px 13px;
    border-radius:13px;
    margin-right:10px;
}

.team {
    display:inline-block;
    background:rgba(55,214,160,.12);
    border:1px solid rgba(55,214,160,.3);
    color:#70e5ba;
    padding:7px 15px;
    border-radius:25px;
    font-size:11px;
    letter-spacing:1px;
    margin-bottom:35px;
}

.hero {
    font:700 clamp(2.5rem,5vw,4rem) 'Outfit';
    line-height:1.12;
    margin-bottom:15px;
}

.hero span {color:#48dba8;}

.desc {
    color:#a3beb1;
    font-size:1rem;
    line-height:1.8;
    max-width:570px;
    margin-bottom:30px;
}

.glass-card {
    background:linear-gradient(145deg,rgba(37,78,67,.64),rgba(14,39,35,.75));
    border:1px solid rgba(166,220,194,.14);
    border-radius:22px;
    padding:25px;
    margin:15px 0;
    box-shadow:0 15px 45px rgba(0,0,0,.15);
}

.label {
    color:#4cdda9;
    font-size:.72rem;
    font-weight:800;
    letter-spacing:2px;
    margin-bottom:12px;
}

.small {color:#9bb7aa;font-size:.85rem;line-height:1.7;}

[data-testid="stFileUploaderDropzone"] {
    background:rgba(8,29,25,.65);
    border:2px dashed rgba(72,219,168,.5);
    border-radius:17px;
    padding:25px;
}

[data-testid="stFileUploaderDropzone"] * {color:#e9f7ef!important;}

[data-testid="stFileUploaderDropzone"] button {
    background:#36c995;
    color:#08231b!important;
    border:0;
    border-radius:10px;
    font-weight:800;
}

.result {
    background:linear-gradient(135deg,rgba(28,72,59,.9),rgba(11,39,34,.95));
    border:1px solid rgba(116,211,169,.2);
    border-top:6px solid var(--c);
    border-radius:20px;
    padding:27px;
    margin:20px 0;
}

.verdict {font:700 2.3rem 'Outfit';color:var(--c);}

.bar {
    height:9px;
    background:rgba(255,255,255,.1);
    border-radius:20px;
    margin:17px 0 9px;
    overflow:hidden;
}

.bar div {height:100%;background:var(--c);}

[data-testid="stImage"] img {
    border-radius:16px;
    border:1px solid rgba(135,207,176,.25);
    box-shadow:0 10px 30px rgba(0,0,0,.2);
}

[data-testid="stImageCaption"] p {color:#a6c3b5!important;}
hr {border-color:rgba(151,204,178,.12);}

.foot {
    text-align:center;
    color:#79998b;
    font-size:.78rem;
    padding:25px 0 10px;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="brand">
    <span class="brand-logo">◈</span>CrackSight
    <span style="font-size:11px;color:#9bb7aa;">SOLAR INTELLIGENCE</span>
</div>

<div class="team">✦ DEVELOPED BY TEAM RUNTIME REBELS</div>

<div class="label">AI POWERED SOLAR INSPECTION</div>

<div class="hero">
    See Beyond<br>
    <span>What Eyes Can See.</span>
</div>

<div class="desc">
    Intelligent electroluminescence analysis to identify
    hidden solar cell damage through AI-powered detection.
</div>
""", unsafe_allow_html=True)

st.markdown("---")


# MODEL
get_model = st.cache_resource(load_model)


# UPLOAD
st.markdown("""
<div class="glass-card">
    <div class="label">01 / IMAGE INPUT</div>
    <h3>Upload Solar Cell Image</h3>
    <div class="small">
        Select an electroluminescence (EL) image
        to begin the AI-powered inspection.
    </div>
</div>
""", unsafe_allow_html=True)

file = st.file_uploader(
    "Upload EL image",
    type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"],
    label_visibility="collapsed"
)

st.caption("Supported formats: PNG, JPG, JPEG, BMP, TIF and TIFF.")


# FOOTER
def footer():
    st.markdown("""
    <hr>
    <div class="foot">
        CRACKSIGHT · SOLAR INTELLIGENCE
        <br><br>
        A PROJECT BY <b style="color:#48dba8">
        TEAM RUNTIME REBELS</b>
        <br><br>
        Student Project · Results should be confirmed by a technician.
    </div>
    """, unsafe_allow_html=True)


if file is None:
    st.markdown("""
    <div class="glass-card">
        <div class="label">HOW IT WORKS</div>
        <h3>Intelligent Defect Analysis</h3>
        <div class="small">
            Upload your EL image to receive an AI prediction,
            model confidence and a visual Grad-CAM heatmap.
        </div>
    </div>
    """, unsafe_allow_html=True)

    footer()
    st.stop()


# IMAGE PROCESSING
try:
    image = Image.open(file).convert("RGB")
except (UnidentifiedImageError, OSError):
    st.error("Unable to read image. Please upload another file.")
    st.stop()


# PREDICTION
st.markdown('<div class="label">02 / AI ANALYSIS</div>',
            unsafe_allow_html=True)

with st.spinner("Analyzing solar cell..."):
    label, confidence, cam = predict(get_model(), image)


# RESULT
color, note = (
    ("#f07869", "Signs of damage found. Send this cell for inspection.")
    if label == 1 else
    ("#43d9a0", "The model found no clear damage in this cell.")
)

st.markdown(f"""
<div class="result" style="--c:{color}">
    <div class="label">AI DETECTION RESULT</div>
    <div class="verdict">{CLASSES[label]}</div>
    <div class="small">{note}</div>
    <div class="bar">
        <div style="width:{confidence:.1%}"></div>
    </div>
    <div class="small">
        MODEL CONFIDENCE: <b style="color:white">{confidence:.1%}</b>
    </div>
</div>
""", unsafe_allow_html=True)


# IMAGE VISUALIZATION
st.markdown('<div class="label">03 / VISUAL INSPECTION</div>',
            unsafe_allow_html=True)
st.subheader("Detection Visualization")

left, right = st.columns(2, gap="large")

left.image(image, caption="Original EL Image", width="stretch")
right.image(overlay(image, cam), caption="Grad-CAM Visualization",
            width="stretch")

st.caption("The heatmap is approximate and does not outline cracks exactly.")


# DISCLAIMER
st.markdown("""
<div class="glass-card">
    <div class="label">IMPORTANT NOTE</div>
    <div class="small">
        CrackSight is an AI-assisted student project.
        Every prediction should be confirmed by a qualified technician.
    </div>
</div>
""", unsafe_allow_html=True)

footer()
