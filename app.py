import streamlit as st
from PIL import Image, UnidentifiedImageError

from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="☀️", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&display=swap');
:root { --night:#0d1b33; --sun:#f5b323; --ink:#14213d; --muted:#5b6780; --line:#d9e0ec; }
.stApp { color:var(--ink); background:
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='90' height='90'%3E%3Cg fill='none' stroke='%231f4477' stroke-opacity='.13' stroke-width='2'%3E%3Cpath d='M18 8H72L82 18V72L72 82H18L8 72V18Z'/%3E%3Cpath d='M8 33H82M8 57H82'/%3E%3C/g%3E%3C/svg%3E"),
    radial-gradient(circle at 90% 0%, #ffd56b 0, rgba(255,213,107,0) 45%),
    linear-gradient(160deg, #fff4d9 0%, #e8f0fb 45%, #c9d9f2 100%);
  background-attachment:fixed; }
.stApp, .stApp p, .stApp h2, .stApp h3, .stApp button { font-family:'Sora',sans-serif; }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:820px; margin-top:3.5rem; margin-bottom:2rem;
  padding:1.5rem 1.8rem 2rem; background:rgba(255,255,255,.9); border-radius:26px;
  box-shadow:0 18px 45px rgba(31,68,119,.18); }
.hero { border-radius:20px; padding:38px 30px 34px; text-align:center; margin-bottom:8px;
  background:
    linear-gradient(rgba(255,255,255,.07) 2px, transparent 2px) 0 0/100% 46px,
    linear-gradient(90deg, rgba(255,255,255,.07) 2px, transparent 2px) 0 0/46px 100%,
    radial-gradient(circle at 50% -20%, #2b4d86, var(--night) 70%);
  box-shadow:0 14px 30px rgba(13,27,51,.25); border-bottom:5px solid var(--sun); }
.hero .name { font:700 3rem 'Sora',sans-serif; color:#fff; letter-spacing:-.02em; }
.hero .tag { color:#c9d6ee; margin-top:4px; }
.stApp h3 { color:var(--ink); }
[data-testid="stFileUploaderDropzone"] { background:#fff; border:2px dashed #9fb0cc;
  border-radius:16px; padding:26px; color:var(--ink); }
[data-testid="stFileUploaderDropzone"] * { color:var(--ink); }
[data-testid="stFileUploaderDropzone"] button { background:var(--sun); border:0; font-weight:600; }
[data-testid="stFileUploaderFile"] * { color:var(--ink); }
[data-testid="stWidgetLabel"] p { color:var(--ink); font-weight:600; }
.result { background:#fff; border:1px solid var(--line); border-left:10px solid var(--c);
  border-radius:16px; padding:22px 26px; margin:10px 0 16px; }
.result .verdict { font-size:2rem; font-weight:700; color:var(--c); }
.result .note { color:var(--muted); }
.bar { height:12px; border-radius:8px; background:#e6ebf3; margin:14px 0 6px; overflow:hidden; }
.bar div { height:100%; background:var(--c); }
[data-testid="stImage"] img { border-radius:14px; box-shadow:0 8px 20px rgba(13,27,51,.18); }
[data-testid="stImageCaption"], [data-testid="stCaptionContainer"] p { color:var(--muted); }
.foot { text-align:center; color:var(--muted); font-size:.85rem; margin-top:28px; }
</style>
<div class="hero">
  <div class="name">☀️ CrackSight</div>
  <div class="tag">Find the damage a solar cell hides from the eye</div>
</div>
""", unsafe_allow_html=True)

get_model = st.cache_resource(load_model)

st.subheader("Solar cell check")
file = st.file_uploader("Upload an EL image of one cell",
                        type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"])


def footer():
    st.markdown('<div class="foot">Student project. A technician should confirm '
                'every result.</div>', unsafe_allow_html=True)


if file is None:
    st.caption("Use an electroluminescence (EL) image. Normal phone photos will "
               "not give meaningful results.")
    footer()
    st.stop()

try:
    image = Image.open(file).convert("RGB")
except (UnidentifiedImageError, OSError):
    st.error("This file could not be read as an image. Try another PNG or JPG.")
    st.stop()

with st.spinner("Checking the cell..."):
    label, confidence, cam = predict(get_model(), image)

color, note = (("#c8362f", "Signs of damage found. Send this cell for inspection.")
               if label == 1 else
               ("#16855b", "The model found no clear damage in this cell."))

st.markdown(f"""
<div class="result" style="--c:{color}">
  <div class="verdict">{CLASSES[label]}</div>
  <div class="note">{note}</div>
  <div class="bar"><div style="width:{confidence:.1%}"></div></div>
  <div class="note">Model confidence: <b>{confidence:.1%}</b></div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns(2)
left.image(image, caption="Your image", width="stretch")
right.image(overlay(image, cam), caption="Where the model looked", width="stretch")
st.caption("The heatmap is approximate and does not outline cracks exactly.")
footer()