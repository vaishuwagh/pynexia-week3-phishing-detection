# Project Report: Image Captioning System

## Objective
Generate a short natural-language description for an uploaded image.

## Tools
Python, Streamlit, Pillow, PyTorch and Hugging Face Transformers.

## Model
The application uses the pretrained Salesforce BLIP image-captioning base model.

## Methodology
1. The user uploads an image through the Streamlit interface.
2. Pillow converts the image to RGB format.
3. The BLIP processor prepares model inputs.
4. The pretrained model generates caption tokens.
5. The processor decodes the tokens into readable text.

## Output
A generated caption is displayed below the uploaded image.

## Requirements and limitations
The pretrained model downloads on first run, so internet access is needed initially. CPU inference may be slow. Captions can be incomplete or incorrect and should be reviewed.

## Future improvements
Add batch processing, caption confidence/quality checks, multilingual captions and evaluation on a labelled image-caption dataset.
