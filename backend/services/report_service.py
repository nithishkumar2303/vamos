import os
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


class ReportService:

    def generate_pdf(self, session, report):

        os.makedirs("reports", exist_ok=True)

        candidate = session["candidate"]

        filename = f"interview_{candidate.get('name','candidate').replace(' ','_')}.pdf"
        filepath = os.path.join("reports", filename)

        doc = SimpleDocTemplate(filepath)

        styles = getSampleStyleSheet()

        story = []

        story.append(Paragraph("<b>AI Interview Report</b>", styles["Title"]))
        story.append(Spacer(1, 20))

        story.append(Paragraph(f"<b>Name:</b> {candidate.get('name')}", styles["Normal"]))
        story.append(Paragraph(f"<b>Email:</b> {candidate.get('email')}", styles["Normal"]))
        story.append(Paragraph(f"<b>Career Domain:</b> {candidate.get('career_domain')}", styles["Normal"]))
        story.append(Spacer(1, 20))

        story.append(Paragraph("<b>Interview Scores</b>", styles["Heading2"]))

        story.append(Paragraph(
            f"Overall Score : {report['overall_score']}",
            styles["Normal"]
        ))

        story.append(Paragraph(
            f"Communication : {report['communication']}",
            styles["Normal"]
        ))

        story.append(Paragraph(
            f"Technical Knowledge : {report['technical_knowledge']}",
            styles["Normal"]
        ))

        story.append(Paragraph(
            f"Problem Solving : {report['problem_solving']}",
            styles["Normal"]
        ))

        story.append(Paragraph(
            f"Confidence : {report['confidence']}",
            styles["Normal"]
        ))

        story.append(Spacer(1, 20))

        story.append(Paragraph("<b>Interview Questions</b>", styles["Heading2"]))

        for i, item in enumerate(session["history"], start=1):

            story.append(
                Paragraph(
                    f"<b>Question {i}</b><br/>{item['question']}",
                    styles["Normal"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Answer:</b> {item['answer']}",
                    styles["Normal"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Score:</b> {item['score']}",
                    styles["Normal"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Feedback:</b> {item['feedback']}",
                    styles["Normal"]
                )
            )

            story.append(Spacer(1, 12))

        story.append(Paragraph("<b>Strengths</b>", styles["Heading2"]))

        for s in report["strengths"]:
            story.append(Paragraph(f"• {s}", styles["Normal"]))

        story.append(Spacer(1, 10))

        story.append(Paragraph("<b>Areas for Improvement</b>", styles["Heading2"]))

        for s in report["areas_for_improvement"]:
            story.append(Paragraph(f"• {s}", styles["Normal"]))

        story.append(Spacer(1, 20))

        story.append(
            Paragraph(
                f"<b>Recommendation:</b> {report['recommendation']}",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Summary:</b><br/>{report['summary']}",
                styles["Normal"]
            )
        )

        doc.build(story)

        return filepath