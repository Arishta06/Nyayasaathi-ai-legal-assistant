from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(answer):

    pdf_file = "NyayaAI_Answer.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>NyayaAI Response</b>", styles["Heading1"]))

    story.append(Paragraph(answer.replace("\n", "<br/>"), styles["BodyText"]))

    doc.build(story)

    return pdf_file