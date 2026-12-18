# Image Captioning System

An image-to-text demo using the pretrained BLIP image-captioning model from Salesforce, with a Streamlit user interface.

## Features
- Upload JPG, JPEG, PNG or WebP images
- Run pretrained image captioning
- Display a generated natural-language caption

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Model and first run
The app downloads `Salesforce/blip-image-captioning-base` from the Hugging Face model hub the first time it runs. A working internet connection is required for the initial download. Model loading and inference may be slow on a CPU; a compatible GPU can improve speed.

## Limitations
Captions may omit details or misidentify objects. Do not use generated captions as authoritative descriptions in safety-critical or high-stakes settings. Test with your own images.
