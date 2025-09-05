from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from io import BytesIO
import streamlit as st

class ResumeBuilder:
    def __init__(self):
        self.templates = {
            'professional': 'Professional Template',
            'modern': 'Modern Template',
            'creative': 'Creative Template'
        }
    
    def create_resume(self, user_profile, template='professional'):
        """Create a resume document from user profile"""
        doc = Document()
        
        # Set document margins
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(0.5)
            section.bottom_margin = Inches(0.5)
            section.left_margin = Inches(0.5)
            section.right_margin = Inches(0.5)
        
        # Header with name and contact info
        self._add_header(doc, user_profile)
        
        # Professional Summary
        self._add_summary(doc, user_profile)
        
        # Skills Section
        self._add_skills(doc, user_profile)
        
        # Education Section
        self._add_education(doc, user_profile)
        
        # Experience Section (if available)
        self._add_experience(doc, user_profile)
        
        return doc
    
    def _add_header(self, doc, profile):
        """Add header with name and contact information"""
        # Name
        name_para = doc.add_paragraph()
        name_run = name_para.add_run(profile.get('name', 'Your Name'))
        name_run.font.size = Pt(20)
        name_run.font.bold = True
        name_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Contact info
        contact_info = []
        if profile.get('email'):
            contact_info.append(f"Email: {profile['email']}")
        if profile.get('phone'):
            contact_info.append(f"Phone: {profile['phone']}")
        if profile.get('location'):
            contact_info.append(f"Location: {profile['location']}")
        
        if contact_info:
            contact_para = doc.add_paragraph(" | ".join(contact_info))
            contact_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add a line break
        doc.add_paragraph()
    
    def _add_summary(self, doc, profile):
        """Add professional summary section"""
        summary_heading = doc.add_paragraph()
        summary_heading.add_run("PROFESSIONAL SUMMARY").font.bold = True
        summary_heading.add_run().add_break()
        
        # Generate a summary based on profile
        experience_years = profile.get('experience_years', 0)
        skills = profile.get('skills', '')
        interests = profile.get('interests', '')
        
        if experience_years > 0:
            summary_text = f"Experienced professional with {experience_years} years in the industry."
        else:
            summary_text = "Motivated and eager professional ready to contribute to organizational success."
        
        if skills:
            summary_text += f" Skilled in {skills.replace(',', ', ')}."
        
        if interests:
            summary_text += f" Passionate about {interests.lower()}."
        
        summary_text += " Committed to continuous learning and delivering high-quality results."
        
        summary_para = doc.add_paragraph(summary_text)
        doc.add_paragraph()  # Line break
    
    def _add_skills(self, doc, profile):
        """Add skills section"""
        if not profile.get('skills'):
            return
        
        skills_heading = doc.add_paragraph()
        skills_heading.add_run("TECHNICAL SKILLS").font.bold = True
        
        skills_list = [skill.strip() for skill in profile['skills'].split(',')]
        skills_text = " • ".join(skills_list)
        doc.add_paragraph(skills_text)
        doc.add_paragraph()  # Line break
    
    def _add_education(self, doc, profile):
        """Add education section"""
        if not profile.get('education'):
            return
        
        education_heading = doc.add_paragraph()
        education_heading.add_run("EDUCATION").font.bold = True
        
        doc.add_paragraph(profile['education'])
        doc.add_paragraph()  # Line break
    
    def _add_experience(self, doc, profile):
        """Add experience section"""
        experience_years = profile.get('experience_years', 0)
        if experience_years == 0:
            return
        
        experience_heading = doc.add_paragraph()
        experience_heading.add_run("PROFESSIONAL EXPERIENCE").font.bold = True
        
        # Since we don't have detailed experience data, create a placeholder
        exp_para = doc.add_paragraph()
        exp_para.add_run("Professional Experience").font.bold = True
        exp_para.add_run(f"\n{experience_years} years of relevant experience")
        exp_para.add_run("\n• Contributed to various projects and initiatives")
        exp_para.add_run("\n• Demonstrated strong problem-solving and analytical skills")
        exp_para.add_run("\n• Collaborated effectively with cross-functional teams")
        
        doc.add_paragraph()  # Line break
    
    def generate_resume_preview(self, user_profile, template='professional'):
        """Generate a text preview of the resume"""
        preview = f"""
**{user_profile.get('name', 'Your Name')}**
Email: {user_profile.get('email', 'your.email@example.com')} | Phone: {user_profile.get('phone', 'Your Phone')} | Location: {user_profile.get('location', 'Your Location')}

**PROFESSIONAL SUMMARY**
"""
        
        experience_years = user_profile.get('experience_years', 0)
        skills = user_profile.get('skills', '')
        interests = user_profile.get('interests', '')
        
        if experience_years > 0:
            preview += f"Experienced professional with {experience_years} years in the industry. "
        else:
            preview += "Motivated and eager professional ready to contribute to organizational success. "
        
        if skills:
            preview += f"Skilled in {skills.replace(',', ', ')}. "
        
        if interests:
            preview += f"Passionate about {interests.lower()}. "
        
        preview += "Committed to continuous learning and delivering high-quality results."
        
        if skills:
            preview += f"""

**TECHNICAL SKILLS**
{skills.replace(',', ' • ')}"""
        
        if user_profile.get('education'):
            preview += f"""

**EDUCATION**
{user_profile['education']}"""
        
        if experience_years > 0:
            preview += f"""

**PROFESSIONAL EXPERIENCE**
**Professional Experience**
{experience_years} years of relevant experience
• Contributed to various projects and initiatives
• Demonstrated strong problem-solving and analytical skills
• Collaborated effectively with cross-functional teams"""
        
        return preview
    
    def save_resume_to_bytes(self, doc):
        """Save document to bytes for download"""
        file_buffer = BytesIO()
        doc.save(file_buffer)
        file_buffer.seek(0)
        return file_buffer.getvalue()
    
    def get_resume_tips(self, user_profile):
        """Get personalized resume tips"""
        tips = []
        
        if not user_profile.get('skills'):
            tips.append("💡 Add technical skills to make your resume more attractive to employers")
        
        if not user_profile.get('education'):
            tips.append("💡 Include your educational background")
        
        experience_years = user_profile.get('experience_years', 0)
        if experience_years == 0:
            tips.append("💡 Consider adding internships, projects, or volunteer work to show experience")
        
        if not user_profile.get('phone') or not user_profile.get('email'):
            tips.append("💡 Make sure to include complete contact information")
        
        # General tips
        tips.extend([
            "💡 Tailor your resume for each job application",
            "💡 Use action verbs to describe your achievements",
            "💡 Keep your resume to 1-2 pages maximum",
            "💡 Proofread carefully for spelling and grammar errors"
        ])
        
        return tips
