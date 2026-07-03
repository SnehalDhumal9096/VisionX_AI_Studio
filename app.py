import streamlit as st
import numpy as np
import cv2
from PIL import Image
import matplotlib.pyplot as plt
from io import BytesIO

# ----------------------------------------------------
# PAGE CONFIGURATION
# ----------------------------------------------------
st.set_page_config(
    page_title="VisionX AI Studio",
    page_icon="🖼️",
    layout="wide"
)
st.info(
    "🚀 Upload your image, apply AI-powered filters, analyze results, and download instantly."
)
def load_css():

    with open("css/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ----------------------------------------------------
# CUSTOM CSS
# ----------------------------------------------------
st.markdown("""
<style>

.main{
    background-color:#F5F7FA;
}

h1{
    color:#0E4C92;
    text-align:center;
}

.stButton>button{
    background-color:#0E4C92;
    color:white;
    border-radius:8px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# TITLE
# ----------------------------------------------------

st.title("🖼️ Professional Image Processing & Analysis Platform")

st.markdown("""

<div style="text-align:center;padding-top:20px;">

<h1 style="font-size:60px;
background:linear-gradient(90deg,#38bdf8,#60a5fa,#2563eb);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;">

🤖 AI IMAGE STUDIO

</h1>

<h3 style="color:white;">

Professional Image Processing Toolkit

</h3>

<p style="color:#cbd5e1;font-size:18px;">

Upload • Enhance • Transform • Download

</p>

</div>

""",unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
        <h2 style="text-align:center;color:#38bdf8;">📸</h2>
        <h3 style="text-align:center;">100+</h3>
        <p style="text-align:center;">Images Processed</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h2 style="text-align:center;color:#38bdf8;">⚡</h2>
        <h3 style="text-align:center;">12</h3>
        <p style="text-align:center;">Filters Available</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h2 style="text-align:center;color:#38bdf8;">🚀</h2>
        <h3 style="text-align:center;">Fast</h3>
        <p style="text-align:center;">Real-Time Processing</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        <h2 style="text-align:center;color:#38bdf8;">💾</h2>
        <h3 style="text-align:center;">PNG</h3>
        <p style="text-align:center;">Download Support</p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------

st.sidebar.markdown("""
# 🤖 AI Control Panel

Adjust the settings below to transform your image.
""")

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="text-align:center;padding:10px;">

<h2 style="color:#38bdf8;">AI IMAGE STUDIO</h2>

<p style="color:#cbd5e1;">
Professional Image Processing Toolkit
</p>

</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

uploaded_file = st.sidebar.file_uploader(
    "Upload Image",
    type=["png","jpg","jpeg"]
)
if uploaded_file is not None:
    st.sidebar.success("✅ Image Uploaded Successfully!")
# ----------------------------------------------------
# STOP IF NO IMAGE
# ----------------------------------------------------

if uploaded_file is None:

    st.info("👈 Upload an image from the left sidebar to begin.")

    st.stop()

# ----------------------------------------------------
# LOAD IMAGE
# ----------------------------------------------------

image = Image.open(uploaded_file).convert("RGB")

image_array = np.array(image)

height, width, channels = image_array.shape
st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("📏 Width", f"{width}px")

with c2:
    st.metric("📐 Height", f"{height}px")

with c3:
    st.metric("🎨 Channels", channels)

# ----------------------------------------------------
# IMAGE INFORMATION
# ----------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.subheader("📋 Image Information")

st.sidebar.write(f"Width : {width}")

st.sidebar.write(f"Height : {height}")

st.sidebar.write(f"Channels : {channels}")

st.sidebar.write(f"Shape : {image_array.shape}")

# ----------------------------------------------------
# OPERATION MENU
# ----------------------------------------------------

operation = st.sidebar.selectbox(

    "Choose Operation",

    [

        "Original",

        "Grayscale",

        "Negative",

        "Brightness",

        "Contrast",

        "Blur",

        "Sharpen",

        "Edge Detection",

        "Rotate",

        "Flip Horizontal",

        "Flip Vertical",

        "Histogram"

    ]

)

# ----------------------------------------------------
# IMAGE DISPLAY
# ----------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<h2 style="text-align:center;
color:#38bdf8;">
🖼️ Image Comparison Dashboard
</h2>
""", unsafe_allow_html=True)
left, right = st.columns([1,1], gap="large")

with left:


    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🖼 Original Image")

    st.image(image, use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")

st.subheader("🤖 AI Analysis Report")

col1, col2 = st.columns(2)

with col1:
    st.info(f"""
📏 Width : {width}px

📐 Height : {height}px

🎨 Channels : {channels}

🖼 Resolution : {width} × {height}
""")

with col2:

    brightness = np.mean(image_array)

    if brightness < 80:
        level = "Dark"
    elif brightness < 170:
        level = "Medium"
    else:
        level = "Bright"

    st.success(f"""
🌞 Brightness : {level}

💾 Format : PNG / JPG

⚡ Status : Successfully Processed

🤖 AI Ready : Yes
""")

# Placeholder for processed image
processed_image = image_array.copy()
# ----------------------------------------------------
# IMAGE PROCESSING OPERATIONS
# ----------------------------------------------------

# ---------- ORIGINAL ----------
with st.spinner("🤖 AI is processing your image..."):
    pass
if operation == "Original":

    processed_image = image_array.copy()


# ---------- GRAYSCALE ----------
elif operation == "Grayscale":

    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)

    processed_image = gray


# ---------- NEGATIVE ----------
elif operation == "Negative":

    processed_image = 255 - image_array


# ---------- BRIGHTNESS ----------
elif operation == "Brightness":

    brightness = st.sidebar.slider(
        "Brightness",
        -100,
        100,
        0
    )

    processed_image = cv2.convertScaleAbs(
        image_array,
        alpha=1,
        beta=brightness
    )


# ---------- CONTRAST ----------
elif operation == "Contrast":

    contrast = st.sidebar.slider(
        "Contrast",
        0.5,
        3.0,
        1.0,
        0.1
    )

    processed_image = cv2.convertScaleAbs(
        image_array,
        alpha=contrast,
        beta=0
    )


# ---------- BLUR ----------
elif operation == "Blur":

    blur = st.sidebar.slider(
        "Blur Strength",
        1,
        25,
        5,
        2
    )

    if blur % 2 == 0:
        blur += 1

    processed_image = cv2.GaussianBlur(
        image_array,
        (blur, blur),
        0
    )


# ---------- SHARPEN ----------
elif operation == "Sharpen":

    kernel = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0]
    ])

    processed_image = cv2.filter2D(
        image_array,
        -1,
        kernel
    )


# ---------- EDGE DETECTION ----------
elif operation == "Edge Detection":

    gray = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    processed_image = cv2.Canny(
        gray,
        100,
        200
    )


# ---------- ROTATE ----------
elif operation == "Rotate":

    angle = st.sidebar.slider(
        "Rotation Angle",
        0,
        360,
        90
    )

    h, w = image_array.shape[:2]

    matrix = cv2.getRotationMatrix2D(
        (w//2, h//2),
        angle,
        1
    )

    processed_image = cv2.warpAffine(
        image_array,
        matrix,
        (w,h)
    )


# ---------- FLIP HORIZONTAL ----------
elif operation == "Flip Horizontal":

    processed_image = cv2.flip(
        image_array,
        1
    )


# ---------- FLIP VERTICAL ----------
elif operation == "Flip Vertical":

    processed_image = cv2.flip(
        image_array,
        0
    )


# ---------- HISTOGRAM ----------
elif operation == "Histogram":

    gray = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    fig, ax = plt.subplots(figsize=(6,4))

    ax.hist(
        gray.ravel(),
        bins=256,
        color="blue"
    )

    ax.set_title("Histogram")

    st.pyplot(fig)

    processed_image = gray
    # ----------------------------------------------------
# SHOW PROCESSED IMAGE
# ----------------------------------------------------

with right:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("""
<h3 style="text-align:center;color:#38bdf8;">
✨ Processed Image
</h3>
""", unsafe_allow_html=True)

    if len(processed_image.shape) == 2:

        st.image(
            processed_image,
            clamp=True,
            use_container_width=True
        )

    else:

        st.image(
            processed_image,
            use_container_width=True
        )

    st.markdown("</div>", unsafe_allow_html=True)


# ----------------------------------------------------
# DOWNLOAD BUTTON
# ----------------------------------------------------

st.markdown("---")

st.markdown("---")

st.subheader("📥 Export Your Image")

st.write("Download the processed image in high quality.")

if len(processed_image.shape) == 2:

    save_image = Image.fromarray(processed_image)

else:

    save_image = Image.fromarray(
        processed_image.astype(np.uint8)
    )

buffer = BytesIO()

save_image.save(buffer, format="PNG")

st.download_button(

    label="⬇ Download Image",

    data=buffer.getvalue(),

    file_name="processed_image.png",

    mime="image/png"

)


# ----------------------------------------------------
# SUCCESS MESSAGE
# ----------------------------------------------------

st.success("✅ Image processed successfully!")


st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px;">

<h3 style="color:#38bdf8;">
🤖 AI Image Studio
</h3>

<p>
Developed by <b>Snehal Dhumal</b>
</p>

<p style="color:gray;">
Built with ❤️ using Streamlit, OpenCV, NumPy & Pillow
</p>

</div>
""", unsafe_allow_html=True)