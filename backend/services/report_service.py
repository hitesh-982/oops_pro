from abc import ABC, abstractmethod
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from models.entities import AnalysisResult
import os

class ReportGenerator(ABC):
    @abstractmethod
    def generate(self, result: AnalysisResult, output_path: str) -> str:
        pass

class PDFReportGenerator(ReportGenerator):
    def generate(self, result: AnalysisResult, output_path: str) -> str:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

        doc = SimpleDocTemplate(output_path, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom Styles
        title_style = styles['Title']
        heading_style = styles['Heading2']
        normal_style = styles['BodyText']
        
        # Title
        story.append(Paragraph(f"LexiScan Analysis Report: {result.document_id}", title_style))
        story.append(Spacer(1, 20))
        
        # Summary Section
        story.append(Paragraph("Executive Summary", heading_style))
        story.append(Spacer(1, 10))
        story.append(Paragraph(result.summary, normal_style))
        story.append(Spacer(1, 20))
        
        # Risk Assessment Section
        story.append(Paragraph("Risk Assessment", heading_style))
        story.append(Spacer(1, 10))
        
        risk_text = f"<b>Score:</b> {result.risk_assessment.score}/100 ({result.risk_assessment.level})<br/><br/>" \
                    f"<b>Explanation:</b> {result.risk_assessment.explanation}"
        story.append(Paragraph(risk_text, normal_style))
        story.append(Spacer(1, 20))
        
        # Clauses Section
        story.append(Paragraph("Detected Clauses", heading_style))
        story.append(Spacer(1, 10))
        
        for clause in result.clauses:
            clause_text = f"<b>{clause.clause_type}:</b> {clause.text}"
            story.append(Paragraph(clause_text, normal_style))
            story.append(Spacer(1, 10))
            
        story.append(Spacer(1, 10))

        # Rewrite Suggestions Section
        if result.rewrite_suggestions:
            story.append(Paragraph("Rewrite Suggestions", heading_style))
            story.append(Spacer(1, 10))
            
            for original, suggestion in result.rewrite_suggestions.items():
                # Create a small table for side-by-side comparison or just list them
                text = f"<b>Original:</b> {original}<br/><br/><b>Suggestion:</b> {suggestion}"
                story.append(Paragraph(text, normal_style))
                story.append(Spacer(1, 15))

        doc.build(story)
        return output_path
