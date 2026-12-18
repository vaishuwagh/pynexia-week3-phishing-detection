import streamlit as st
from PIL import Image
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration

st.set_page_config(page_title="Image Captioning", page_icon="🖼️")
st.title("🖼️ Image Captioning with BLIP")
st.write("Upload an image and generate a short caption using a pretrained vision-language model.")

@st.cache_resource
def load_model():
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    model.eval()
    return processor, model

uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "webp"])
if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Uploaded image", use_container_width=True)
    if st.button("Generate caption", type="primary"):
        with st.spinner("Loading model and generating caption. First run may take time..."):
            try:
                processor, model = load_model()
                inputs = processor(images=image, return_tensors="pt")
                with torch.no_grad():
                    output = model.generate(**inputs, max_new_tokens=40)
                caption = processor.decode(output[0], skip_special_tokens=True)
                st.success(caption)
            except Exception as exc:
                st.error(f"Could not generate a caption: {exc}")
                st.info("Check your internet connection and install all requirements. The pretrained model downloads on first run.")
else:
    st.info("Upload an image to begin.")
