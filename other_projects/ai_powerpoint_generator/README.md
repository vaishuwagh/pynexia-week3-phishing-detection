# AI PowerPoint Generator

A Streamlit application that creates editable PowerPoint presentations from a topic and user-provided slide outline.

## Features
- Enter a presentation title
- Enter slide sections separated by blank lines
- Use the first line of each section as the slide heading
- Convert remaining lines into bullet points
- Download an editable `.pptx` file

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Input format
Separate each slide section with a blank line. The first line becomes the slide title; following lines become bullet points.

## Implementation note
This starter implementation uses a presentation template and your supplied outline. It does not currently call a generative AI service or invent slide content. You can extend it with an LLM API after adding secure API-key handling.
