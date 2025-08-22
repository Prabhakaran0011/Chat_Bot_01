#!/usr/bin/env python3
"""
Script to create sample drug information PDFs for testing the chatbot.
This creates realistic-looking drug label PDFs with common medication information.
"""

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import os
from pathlib import Path

def create_sample_drug_pdf(filename, drug_info):
    """Create a sample drug information PDF"""
    
    # Create the PDF document
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        textColor=colors.darkblue,
        alignment=1  # Center alignment
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=12,
        spaceBefore=12,
        spaceAfter=6,
        textColor=colors.darkred
    )
    
    # Build the document content
    story = []
    
    # Title
    story.append(Paragraph(f"PRESCRIBING INFORMATION", title_style))
    story.append(Paragraph(f"{drug_info['brand_name']} ({drug_info['generic_name']})", title_style))
    story.append(Spacer(1, 12))
    
    # Drug identification
    story.append(Paragraph("DRUG IDENTIFICATION", heading_style))
    story.append(Paragraph(f"<b>Brand Name:</b> {drug_info['brand_name']}", styles['Normal']))
    story.append(Paragraph(f"<b>Generic Name:</b> {drug_info['generic_name']}", styles['Normal']))
    story.append(Paragraph(f"<b>Strength:</b> {drug_info['strength']}", styles['Normal']))
    story.append(Paragraph(f"<b>Dosage Form:</b> {drug_info['dosage_form']}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Indications
    story.append(Paragraph("INDICATIONS AND USAGE", heading_style))
    for indication in drug_info['indications']:
        story.append(Paragraph(f"• {indication}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Dosage and Administration
    story.append(Paragraph("DOSAGE AND ADMINISTRATION", heading_style))
    for dosage in drug_info['dosage']:
        story.append(Paragraph(f"• {dosage}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Contraindications
    story.append(Paragraph("CONTRAINDICATIONS", heading_style))
    for contraindication in drug_info['contraindications']:
        story.append(Paragraph(f"• {contraindication}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Warnings and Precautions
    story.append(Paragraph("WARNINGS AND PRECAUTIONS", heading_style))
    for warning in drug_info['warnings']:
        story.append(Paragraph(f"• {warning}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Adverse Reactions
    story.append(Paragraph("ADVERSE REACTIONS", heading_style))
    story.append(Paragraph("Most common adverse reactions include:", styles['Normal']))
    for reaction in drug_info['adverse_reactions']:
        story.append(Paragraph(f"• {reaction}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Drug Interactions
    story.append(Paragraph("DRUG INTERACTIONS", heading_style))
    for interaction in drug_info['interactions']:
        story.append(Paragraph(f"• {interaction}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Special Populations
    story.append(Paragraph("USE IN SPECIFIC POPULATIONS", heading_style))
    story.append(Paragraph(f"<b>Pregnancy:</b> {drug_info['pregnancy']}", styles['Normal']))
    story.append(Paragraph(f"<b>Nursing Mothers:</b> {drug_info['nursing']}", styles['Normal']))
    story.append(Paragraph(f"<b>Pediatric Use:</b> {drug_info['pediatric']}", styles['Normal']))
    story.append(Paragraph(f"<b>Geriatric Use:</b> {drug_info['geriatric']}", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Overdosage
    story.append(Paragraph("OVERDOSAGE", heading_style))
    story.append(Paragraph(drug_info['overdosage'], styles['Normal']))
    
    # Build the PDF
    doc.build(story)
    print(f"Created {filename}")

def main():
    """Create sample drug information PDFs"""
    
    # Create data directory
    data_dir = Path("../data/samples")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Sample drug information
    drugs = [
        {
            'brand_name': 'Lisinopril',
            'generic_name': 'lisinopril',
            'strength': '10 mg',
            'dosage_form': 'Tablets',
            'indications': [
                'Treatment of hypertension in adults and pediatric patients 6 years of age and older',
                'Treatment of heart failure',
                'Treatment of acute myocardial infarction'
            ],
            'dosage': [
                'Hypertension: Initial dose 10 mg once daily. Maintenance dose 20-40 mg once daily.',
                'Heart failure: Initial dose 5 mg once daily. Target dose 20-35 mg once daily.',
                'Post-MI: Initial dose 5 mg within 24 hours, then 5 mg after 24 hours, then 10 mg daily.'
            ],
            'contraindications': [
                'History of angioedema related to previous ACE inhibitor treatment',
                'Hereditary or idiopathic angioedema',
                'Co-administration with aliskiren in patients with diabetes'
            ],
            'warnings': [
                'Angioedema: Can occur at any time during treatment',
                'Hypotension: Monitor blood pressure especially after initial dose',
                'Hyperkalemia: Monitor serum potassium levels',
                'Renal impairment: Monitor kidney function'
            ],
            'adverse_reactions': [
                'Dizziness (12%)',
                'Headache (6%)',
                'Fatigue (3%)',
                'Diarrhea (3%)',
                'Cough (2%)'
            ],
            'interactions': [
                'Potassium supplements: Increased risk of hyperkalemia',
                'NSAIDs: May reduce antihypertensive effect',
                'Lithium: Increased lithium levels and toxicity',
                'Diuretics: Enhanced hypotensive effect'
            ],
            'pregnancy': 'Category D. Can cause fetal harm when administered to pregnant women.',
            'nursing': 'Excreted in human milk. Caution should be exercised.',
            'pediatric': 'Safety and effectiveness established in patients 6 years and older.',
            'geriatric': 'No overall differences in safety or effectiveness observed.',
            'overdosage': 'Most likely manifestation is hypotension. Treatment is supportive. Hemodialysis may be considered.'
        },
        {
            'brand_name': 'Metformin HCl',
            'generic_name': 'metformin hydrochloride',
            'strength': '500 mg',
            'dosage_form': 'Extended-Release Tablets',
            'indications': [
                'Treatment of type 2 diabetes mellitus as an adjunct to diet and exercise',
                'May be used as monotherapy or in combination with other antidiabetic agents'
            ],
            'dosage': [
                'Initial dose: 500 mg once daily with evening meal',
                'Maintenance dose: 1500-2000 mg once daily with evening meal',
                'Maximum dose: 2000 mg once daily'
            ],
            'contraindications': [
                'Severe renal impairment (eGFR below 30 mL/min/1.73 m²)',
                'Acute or chronic metabolic acidosis',
                'History of lactic acidosis',
                'Hypersensitivity to metformin'
            ],
            'warnings': [
                'Lactic acidosis: Rare but serious complication',
                'Renal function: Monitor before and during treatment',
                'Vitamin B12 deficiency: Long-term use may decrease B12 levels',
                'Radiologic studies: Discontinue before iodinated contrast procedures'
            ],
            'adverse_reactions': [
                'Diarrhea (53%)',
                'Nausea/vomiting (26%)',
                'Flatulence (12%)',
                'Abdominal discomfort (7%)',
                'Indigestion (7%)',
                'Asthenia (9%)',
                'Headache (6%)'
            ],
            'interactions': [
                'Alcohol: Increases risk of lactic acidosis',
                'Iodinated contrast: May cause acute kidney injury',
                'Carbonic anhydrase inhibitors: May increase risk of lactic acidosis',
                'Insulin/sulfonylureas: May increase risk of hypoglycemia'
            ],
            'pregnancy': 'Category B. No adequate and well-controlled studies in pregnant women.',
            'nursing': 'Excreted in human milk. Consider discontinuing nursing or drug.',
            'pediatric': 'Safety and effectiveness established in patients 10 years and older.',
            'geriatric': 'Use with caution due to potential for decreased renal function.',
            'overdosage': 'Lactic acidosis has occurred. Hemodialysis may be useful for removal of accumulated drug.'
        },
        {
            'brand_name': 'Amoxicillin',
            'generic_name': 'amoxicillin',
            'strength': '250 mg',
            'dosage_form': 'Capsules',
            'indications': [
                'Treatment of infections caused by susceptible strains of bacteria',
                'Respiratory tract infections',
                'Urinary tract infections',
                'Skin and skin structure infections'
            ],
            'dosage': [
                'Adults: 250-500 mg every 8 hours or 500-875 mg every 12 hours',
                'Children: 20-40 mg/kg/day divided every 8 hours',
                'Severe infections: Higher doses may be needed'
            ],
            'contraindications': [
                'History of allergic reaction to penicillins',
                'History of allergic reaction to cephalosporins',
                'Infectious mononucleosis'
            ],
            'warnings': [
                'Serious hypersensitivity reactions: Can be fatal',
                'Clostridioides difficile-associated diarrhea: Monitor for symptoms',
                'Development of drug-resistant bacteria: Use only when indicated',
                'Superinfection: May result in overgrowth of non-susceptible organisms'
            ],
            'adverse_reactions': [
                'Diarrhea (9%)',
                'Nausea (3%)',
                'Vomiting (1%)',
                'Rash (3%)',
                'Urticaria (1%)'
            ],
            'interactions': [
                'Probenecid: Increases amoxicillin blood levels',
                'Oral contraceptives: May reduce effectiveness',
                'Warfarin: May enhance anticoagulant effect',
                'Methotrexate: May increase methotrexate toxicity'
            ],
            'pregnancy': 'Category B. Reproduction studies show no evidence of harm to fetus.',
            'nursing': 'Excreted in human milk. Use with caution in nursing mothers.',
            'pediatric': 'Safety and effectiveness established in pediatric patients.',
            'geriatric': 'No overall differences in safety or effectiveness observed.',
            'overdosage': 'Symptoms may include nausea, vomiting, and diarrhea. Treatment is supportive.'
        }
    ]
    
    # Create PDFs
    for i, drug in enumerate(drugs, 1):
        filename = data_dir / f"sample_drug_{i}_{drug['generic_name'].replace(' ', '_')}.pdf"
        create_sample_drug_pdf(str(filename), drug)
    
    print(f"\nCreated {len(drugs)} sample drug information PDFs in {data_dir}")
    print("These files can be used to test the Healthcare Drug Information Chatbot.")

if __name__ == "__main__":
    main()