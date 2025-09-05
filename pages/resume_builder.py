import streamlit as st
from utils.database import get_user_profile, save_resume
from utils.resume_builder import ResumeBuilder
from utils.translations import get_text
from datetime import datetime

def show_resume_builder():
    """Display resume builder page"""
    st.header(get_text("Build Your Resume", st.session_state.language))
    
    # Check if user has a profile
    user_profile = get_user_profile(st.session_state.user_id)
    if not user_profile:
        st.warning("Please complete your profile first to build your resume.")
        if st.button("Complete Profile"):
            st.session_state.current_page = 'Profile'
            st.rerun()
        return
    
    # Initialize resume builder
    resume_builder = ResumeBuilder()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Resume Options")
        
        # Template selection
        template = st.selectbox(
            get_text("Template", st.session_state.language),
            options=list(resume_builder.templates.keys()),
            format_func=lambda x: resume_builder.templates[x],
            help="Choose a template style for your resume"
        )
        
        st.divider()
        
        # Resume tips
        st.subheader("💡 Resume Tips")
        tips = resume_builder.get_resume_tips(user_profile)
        for tip in tips[:5]:  # Show first 5 tips
            st.write(tip)
        
        # Build resume button
        if st.button("📄 Generate Resume", type="primary", use_container_width=True):
            with st.spinner("Building your resume..."):
                # Generate resume document
                resume_doc = resume_builder.create_resume(user_profile, template)
                
                # Save to session state for download
                st.session_state.resume_doc = resume_doc
                st.session_state.resume_template = template
                
                # Save to database
                save_resume(st.session_state.user_id, template, "Resume generated")
                
                st.success("✅ Resume generated successfully!")
    
    with col2:
        st.subheader(get_text("Resume Preview", st.session_state.language))
        
        # Generate and display preview
        preview_text = resume_builder.generate_resume_preview(user_profile, template)
        
        # Display preview in a styled container
        st.markdown("""
        <div style="
            background: white;
            padding: 2rem;
            border-radius: 10px;
            border: 1px solid #e0e0e0;
            font-family: 'Times New Roman', serif;
            line-height: 1.6;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        ">
        """ + preview_text.replace('\n', '<br>').replace('**', '<strong>').replace('**', '</strong>') + """
        </div>
        """, unsafe_allow_html=True)
    
    # Download section
    if 'resume_doc' in st.session_state:
        st.divider()
        st.subheader("Download Your Resume")
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col2:
            # Generate download data
            resume_bytes = resume_builder.save_resume_to_bytes(st.session_state.resume_doc)
            
            # Create filename
            user_name = user_profile.get('name', 'User').replace(' ', '_')
            filename = f"{user_name}_Resume_{datetime.now().strftime('%Y%m%d')}.docx"
            
            st.download_button(
                label="📥 Download Resume (DOCX)",
                data=resume_bytes,
                file_name=filename,
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                type="primary",
                use_container_width=True
            )
    
    # Additional resume resources
    st.divider()
    st.subheader("Additional Resources")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📝 Writing Tips**
        • Use action verbs (achieved, developed, led)
        • Quantify your accomplishments with numbers
        • Tailor your resume for each job application
        • Keep it concise (1-2 pages maximum)
        """)
    
    with col2:
        st.markdown("""
        **🎯 Formatting Tips**
        • Use consistent formatting throughout
        • Choose a professional font
        • Ensure adequate white space
        • Use bullet points for easy reading
        """)
    
    with col3:
        st.markdown("""
        **✅ Final Checklist**
        • Proofread for spelling and grammar
        • Check contact information accuracy
        • Ensure all dates are correct
        • Save in multiple formats (PDF, DOCX)
        """)
    
    # Resume improvement suggestions
    st.divider()
    st.subheader("Improve Your Resume")
    
    # Analyze current profile for improvement suggestions
    improvements = []
    
    if not user_profile.get('skills') or len(user_profile.get('skills', '').split(',')) < 5:
        improvements.append("Add more relevant skills to strengthen your profile")
    
    if not user_profile.get('interests'):
        improvements.append("Include your professional interests and career goals")
    
    if user_profile.get('experience_years', 0) == 0:
        improvements.append("Consider adding internships, projects, or volunteer work")
    
    if user_profile.get('education', '').count(' ') < 3:
        improvements.append("Provide more detailed education information")
    
    if improvements:
        st.write("**Suggestions to strengthen your resume:**")
        for improvement in improvements:
            st.write(f"• {improvement}")
        
        if st.button("Update Profile", type="secondary"):
            st.session_state.current_page = 'Profile'
            st.rerun()
    else:
        st.success("🎉 Your profile looks comprehensive for resume building!")
    
    # Industry-specific resume tips
    if 'career_suggestions' in st.session_state:
        st.divider()
        st.subheader("Industry-Specific Tips")
        
        top_career = st.session_state.career_suggestions[0]['title']
        
        industry_tips = {
            'Software Engineer': [
                "Include GitHub profile and portfolio links",
                "List programming languages and frameworks",
                "Highlight specific projects and technologies used",
                "Mention contributions to open source projects"
            ],
            'Data Scientist': [
                "Include links to data science portfolios",
                "Highlight statistical and machine learning skills",
                "Mention experience with data visualization tools",
                "Include relevant certifications and courses"
            ],
            'Product Manager': [
                "Highlight cross-functional collaboration experience",
                "Include metrics and KPIs you've improved",
                "Mention product launches and user growth",
                "Show understanding of user research and analytics"
            ]
        }
        
        if top_career in industry_tips:
            st.write(f"**For {top_career} positions:**")
            for tip in industry_tips[top_career]:
                st.write(f"• {tip}")
