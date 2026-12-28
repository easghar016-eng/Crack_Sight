
import streamlit as st
from PIL import Image, UnidentifiedImageError
from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="🔬", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Manrope:wght@400;600;700&display=swap');

.stApp {
 background: radial-gradient(at 5% 5%,#173b50,transparent 35%),
 radial-gradient(at 95% 20%,#35244d,transparent 35%),
 radial-gradient(at 70% 100%,#10443d,transparent 40%),#0b101b;
 color:#f4f5fa;
 font-family:'Manrope',sans-serif;
}
.block-container {max-width:1200px;padding-top:2rem;}
h1,h2,h3 {font-family:'Outfit';color:#f4f5fa;}
.brand {font:800 1.7rem 'Outfit';color:#fff;}
.logo {display:inline-block;background:linear-gradient(135deg,#38e0c0,#8065ff);
 padding:9px 13px;border-radius:13px;margin-right:10px;}
.tag {font-size:11px;letter-spacing:3px;color:#55ddce;margin-top:55px;}
.hero {font:700 3.5rem 'Outfit';line-height:1.1;margin:15px 0;}
.hero span {background:linear-gradient(90deg,#42e4c3,#a68aff);
 -webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.desc {color:#a8b2c7;line-height:1.8;max-width:600px;}
.card {background:linear-gradient(135deg,rgba(38,55,78,.75),
 rgba(28,30,52,.75));border:1px solid #39465d;
 border-radius:20px;padding:24px;margin:12px 0;}
.upload-card {background:linear-gradient(135deg,rgba(24,76,79,.7),
 rgba(36,39,66,.8));border:1px solid #36bcb2;
 border-radius:20px;padding:24px;}
.info-card {background:linear-gradient(135deg,rgba(76,54,105,.55),
 rgba(32,37,62,.8));border:1px solid #8065a9;
 border-radius:18px;padding:20px;}
.label {font-size:11px;letter-spacing:2px;color:#51ddc9;font-weight:700;}
.small {color:#a8b2c7;font-size:13px;line-height:1.7;}
[data-testid="stFileUploaderDropzone"] {
 background:rgba(12,24,39,.8);border:2px dashed #4bcbbb;
 border-radius:15px;padding:20px;
}
[data-testid="stFileUploaderDropzone"] * {color:#fff!important;}
[data-testid="stFileUploaderDropzone"] button {
 background:#45d8c0;color:#10232b!important;border:0;
}
.result {background:linear-gradient(120deg,rgba(37,57,75,.9),
 rgba(45,37,68,.85));border:1px solid #52627b;
 border-left:5px solid var(--c);border-radius:18px;padding:25px;margin:15px 0;}
.verdict {font:700 2.4rem 'Outfit';color:var(--c);}
.bar {height:9px;background:#354052;border-radius:10px;margin:15px 0;}
.bar div {height:9px;background:var(--c);border-radius:10px;}
[data-testid="stImage"] img {border-radius:15px;border:1px solid #52627b;}
[data-testid="stImageCaption"] p {color:#aebbd0;}
hr {border-color:#303b50;}
.foot {text-align:center;color:#8998ad;font-size:12px;margin-top:30px;}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="brand"><span class="logo">◈</span>CrackSight</div>
<div class="tag">INTELLIGENT SOLAR INSPECTION / AI TECHNOLOGY</div>
<div class="hero">Discover What<br><span>Lies Beneath.</span></div>
<div class="desc">An intelligent approach to solar cell inspection.
Detect hidden defects through AI-powered electroluminescence
analysis and visualize the areas that matter.</div>
""", unsafe_allow_html=True)

st.markdown("---")

# MODEL
get_model = st.cache_resource(load_model)

# MAIN LAYOUT
left, right = st.columns([1.5, 1], gap="large")

with left:
    st.markdown("""
    <div class="upload-card">
    <div class="label">01 / IMAGE UPLOAD</div>
    <h3>Inspect Your Solar Cell</h3>
    <p class="small">Upload an electroluminescence image to start
    the intelligent inspection process.</p>
    </div>
    """, unsafe_allow_html=True)

    file = st.file_uploader("Upload EL image",
        type=["png","jpg","jpeg","bmp","tif","tiff"],
        label_visibility="collapsed")

with right:
    st.markdown("""
    <div class="info-card">
    <div class="label">ANALYSIS SYSTEM</div>
    <h3>AI Detection</h3>
    <p class="small">01 &nbsp; Image processing</p>
    <p class="small">02 &nbsp; Defect classification</p>
    <p class="small">03 &nbsp; Confidence estimation</p>
    <p class="small">04 &nbsp; Grad-CAM visualization</p>
    <hr>
    <span style="color:#55ddce">●</span>
    <span class="small"> Ready for inspection</span>
    </div>
    """, unsafe_allow_html=True)

# PREDICTION
if file is not None:
    try:
        image = Image.open(file).convert("RGB")
    except (UnidentifiedImageError, OSError):
        st.error("Unable to read image. Upload another file.")
        st.stop()

    with st.spinner("Analyzing solar cell..."):
        label, confidence, cam = predict(get_model(), image)

    color, note = (
        ("#ff8b85","Signs of damage found. Send this cell for inspection.")
        if label == 1 else
        ("#4ce0b0","The model found no clear damage in this cell.")
    )

    st.markdown(f"""
    <div class="label">02 / DETECTION REPORT</div>
    <div class="result" style="--c:{color}">
    <div class="label">AI ANALYSIS RESULT</div>
    <div class="verdict">{CLASSES[label]}</div>
    <p class="small">{note}</p>
    <div class="bar"><div style="width:{confidence:.1%}"></div></div>
    <b>Confidence: {confidence:.1%}</b>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="label">03 / VISUAL ANALYSIS</div>',
                unsafe_allow_html=True)
    st.subheader("Image Comparison")

    a, b = st.columns(2, gap="large")
    a.image(image,caption="Original EL Image",width="stretch")
    b.image(overlay(image,cam),caption="Grad-CAM Heatmap",width="stretch")
    st.caption("Heatmap is approximate and does not outline cracks exactly.")

else:
    st.markdown("""
    <div class="card">
    <div class="label">YOUR INSPECTION WORKSPACE</div>
    <h3>Ready to Reveal Hidden Defects?</h3>
    <p class="small">Upload an EL image to explore AI-powered
    solar cell inspection, prediction and visual analysis.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<hr>
<div class="foot">
CRACKSIGHT &nbsp; · &nbsp; SOLAR INTELLIGENCE<br><br>
Student Project | Results require technician confirmation.
</div>
""", unsafe_allow_html=True)
