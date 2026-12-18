import io
import re
import streamlit as st
from pptx import Presentation
from pptx.util import Inches, Pt

st.set_page_config(page_title="AI PowerPoint Generator", page_icon="📊")
st.title("📊 AI PowerPoint Generator")
st.write("Create a presentation from a topic and your own outline. This starter version uses a structured template and does not call an external AI API.")

topic = st.text_input("Presentation topic", "Introduction to Artificial Intelligence")
outline = st.text_area(
    "Enter slide content (one slide per section; use a heading followed by bullet lines)",
    "What is Artificial Intelligence?\nAI enables computers to perform tasks that usually require human intelligence.\nExamples include language processing, vision and prediction.\n\nApplications\nHealthcare: assist with image analysis.\nEducation: support personalized learning.\nBusiness: automate repetitive workflows.\n\nBenefits and Challenges\nBenefits: speed, scale and decision support.\nChallenges: bias, privacy and reliability."
)
if st.button("Generate PowerPoint", type="primary"):
    sections = [s.strip() for s in re.split(r"\n\s*\n", outline) if s.strip()]
    if not topic.strip() or not sections:
        st.error("Enter a topic and at least one slide section.")
    else:
        prs = Presentation()
        title_slide = prs.slides.add_slide(prs.slide_layouts[0])
        title_slide.shapes.title.text = topic.strip()
        title_slide.placeholders[1].text = "Generated presentation"
        for section in sections:
            lines = [line.strip(" •-\t") for line in section.splitlines() if line.strip()]
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            slide.shapes.title.text = lines[0][:90]
            body = slide.placeholders[1].text_frame
            body.clear()
            for i, line in enumerate(lines[1:] or ["Add your key points here."]):
                p = body.paragraphs[0] if i == 0 else body.add_paragraph()
                p.text = line
                p.level = 0
                p.font.size = Pt(22)
        buffer = io.BytesIO()
        prs.save(buffer)
        buffer.seek(0)
        st.success(f"Created a presentation with {len(sections) + 1} slides.")
        st.download_button("Download PowerPoint", data=buffer.getvalue(), file_name="generated_presentation.pptx", mime="application/vnd.openxmlformats-officedocument.presentationml.presentation")
        st.caption("Review and edit the slides before submitting. The content is based on the outline you entered.")
