# Project Report: AI PowerPoint Generator

## Objective
Create an editable PowerPoint presentation from a topic and a user-provided outline.

## Tools
Python, Streamlit and python-pptx.

## Methodology
1. The user enters a presentation topic.
2. The user supplies slide sections separated by blank lines.
3. The first line of each section becomes the slide heading.
4. Remaining lines become bullet points.
5. python-pptx builds an editable presentation and Streamlit provides a download.

## Output
A downloadable .pptx presentation containing a title slide and content slides.

## Implementation note
This starter version uses structured templates and user-supplied content. It does not yet connect to a generative AI model or automatically research a topic. The project can be extended with an LLM API using secure API-key handling.

## Future improvements
Add AI-generated outlines, theme selection, charts, images, speaker notes and slide-quality checks.
