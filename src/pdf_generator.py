from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from models import Prescription, Patient, Drug
from datetime import datetime

class PrescriptionPDFGenerator:
    """Generate PDF prescriptions"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.styles.add(ParagraphStyle(
            name='PrescriptionTitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            spaceAfter=20,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        ))
        
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            spaceBefore=15,
            textColor=colors.darkblue
        ))
        
        self.styles.add(ParagraphStyle(
            name='DrugInfo',
            parent=self.styles['Normal'],
            fontSize=12,
            spaceAfter=8,
            leftIndent=20
        ))
    
    def generate_prescription_pdf(self, prescription: Prescription, filename: str, patient_age: str = None):
        """Generate a PDF prescription with new structure"""
        doc = SimpleDocTemplate(filename, pagesize=A4)
        story = []
        
        # Doctor information first
        doctor_info = Paragraph("""
        <b>Dr OUNISSI Yasmina Epse DJARI</b><br/>
        Spécialiste en gynécologie obstétrique<br/>
        Ancienne maître assistante des hôpitaux d'Alger<br/>
        Ordre des Médecins: 16/3773<br/>
        Cité CENESTAL Bt D N50 Réghaïa<br/>
        Tel: 023 62 71 14 / 0555 60 22 32
        """, self.styles['Normal'])
        
        story.append(doctor_info)
        story.append(Spacer(1, 20))
        
        # Date on the right after doctor info
        date_paragraph = Paragraph(f"<b>Réghaïa, le {prescription.prescription_date.strftime('%d/%m/%Y')}</b>", 
                                  ParagraphStyle('DateStyle', parent=self.styles['Normal'], 
                                               fontSize=12, alignment=TA_RIGHT))
        story.append(date_paragraph)
        story.append(Spacer(1, 30))
        
        # Patient information
        patient = prescription.patient
        
        # Use provided age or calculate from date of birth
        age = "N/A"
        if patient_age:
            # Remove "ans" suffix if present
            age = patient_age.replace(" ans", "")
        elif patient.date_of_birth:
            try:
                from datetime import datetime
                birth_date = datetime.strptime(patient.date_of_birth, "%d/%m/%Y")
                today = datetime.now()
                age = str(today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day)))
            except:
                age = "N/A"
        
        patient_info = f"""
        <b>Patiente:</b> {patient.first_name} {patient.last_name.upper()}<br/>
        <b>Âge:</b> {age} ans
        """
        
        story.append(Paragraph(patient_info, self.styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Prescription drugs
        if prescription.drugs:
            # Create table for drugs with flexible column widths and text wrapping
            drug_data = [['Médicament', 'Présentation', 'Posologie', 'Durée/Qté']]
            for drug in prescription.drugs:
                # Use Paragraph objects for text wrapping
                drug_data.append([
                    Paragraph(drug.name, self.styles['Normal']),
                    Paragraph(drug.presentation, self.styles['Normal']),
                    Paragraph(drug.posology, self.styles['Normal']),
                    Paragraph(drug.duration, self.styles['Normal'])
                ])
            
            # Use flexible column widths that allow for text wrapping
            drug_table = Table(drug_data, colWidths=[2.5*inch, 1.8*inch, 2.5*inch, 1.2*inch])
            drug_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 1), (-1, -1), 6)
            ]))
            
            story.append(drug_table)
        else:
            story.append(Paragraph("Aucun médicament prescrit", self.styles['Normal']))
        
        story.append(Spacer(1, 50))
        
        # Doctor signature area - right aligned
        signature_data = [
            ["", "Dr OUNISSI Yasmina Epse DJARI"]
        ]
        
        signature_table = Table(signature_data, colWidths=[4*inch, 2*inch])
        signature_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('FONTSIZE', (1, 0), (1, 0), 12),
            ('FONTNAME', (1, 0), (1, 0), 'Helvetica-Bold'),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10)
        ]))
        
        story.append(signature_table)
        
        # Build PDF
        doc.build(story)
        return filename
