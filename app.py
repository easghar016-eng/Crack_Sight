import streamlit as st
from PIL import Image, UnidentifiedImageError

from gradcam import CLASSES, load_model, overlay, predict

st.set_page_config(page_title="CrackSight", page_icon="🔎", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Manrope:wght@400;600;700&display=swap');
:root { --green:#0f4c3a; --gold:#e9b949; --ink:#17271f; --muted:#5c6f65; }
.stApp { background:linear-gradient(180deg,#0f4c3a 0, #0f4c3a 290px, #f3f6f2 290px); color:var(--ink); }
.stApp p, .stApp button { font-family:'Manrope',sans-serif; }
.stApp h3 { color:var(--ink); font-family:'Fraunces',serif; }
header[data-testid="stHeader"] { background:transparent; }
header[data-testid="stHeader"] * { color:#fff; }
.block-container { max-width:780px; padding-top:3.5rem; }
.hero { text-align:center; margin-bottom:22px; }
.hero img { width:68px; height:68px; }
.hero .name { font:700 2.8rem 'Fraunces',serif; color:#fff; }
.hero .tag { color:#cfe3d9; }
[data-testid="stFileUploaderDropzone"] { background:#fff; border:2px dashed #9dbbab;
  border-radius:16px; padding:28px; box-shadow:0 14px 34px rgba(10,50,38,.16); }
[data-testid="stFileUploaderDropzone"] *, [data-testid="stFileUploaderFile"] * { color:var(--ink); }
[data-testid="stFileUploaderDropzone"] button { background:var(--gold); border:0; font-weight:700; }
.result { background:#fff; border-top:8px solid var(--c); border-radius:16px; text-align:center;
  padding:22px 26px; margin:14px 0 18px; box-shadow:0 10px 26px rgba(10,50,38,.12); }
.result .verdict { font:700 2.3rem 'Fraunces',serif; color:var(--c); }
.result .note { color:var(--muted); }
.bar { height:10px; border-radius:8px; background:#e3ebe6; margin:14px 0 6px; overflow:hidden; }
.bar div { height:100%; background:var(--c); }
[data-testid="stImage"] img { border-radius:14px; border:6px solid #fff; box-shadow:0 8px 20px rgba(10,50,38,.16); }
[data-testid="stImageCaption"], [data-testid="stCaptionContainer"] p { color:var(--muted); }
.foot { text-align:center; color:var(--muted); font-size:.85rem; margin-top:28px; }
</style>
<div class="hero">
  <img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAxMDAgMTAwJz48cGF0aCBkPSdNMjQgNkg3Nkw5NCAyNFY3Nkw3NiA5NEgyNEw2IDc2VjI0WicgZmlsbD0nIzBmNGMzYScvPjxwYXRoIGQ9J002IDM2SDk0TTYgNjRIOTQnIHN0cm9rZT0nIzhmYmZhOScgc3Ryb2tlLXdpZHRoPSczJy8+PHBhdGggZD0nTTYyIDZMNDUgMzRMNTcgNTBMMzggNzBMNDQgOTQnIGZpbGw9J25vbmUnIHN0cm9rZT0nI2U5Yjk0OScgc3Ryb2tlLXdpZHRoPSc2JyBzdHJva2UtbGluZWpvaW49J3JvdW5kJy8+PC9zdmc+" alt="CrackSight logo">
  <div class="name">CrackSight</div>
  <div class="tag">Find the damage a solar cell hides from the eye</div>
</div>
""", unsafe_allow_html=True)

get_model = st.cache_resource(load_model)

file = st.file_uploader("Upload an EL image of one cell",
                        type=["png", "jpg", "jpeg", "bmp", "tif", "tiff"],
                        label_visibility="collapsed")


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

color, note = (("#b8432f", "Signs of damage found. Send this cell for inspection.")
               if label == 1 else
               ("#1c7a55", "The model found no clear damage in this cell."))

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