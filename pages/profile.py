import streamlit as st
from utils.database import save_user_profile, get_user_profile
from utils.translations import get_text

def show_profile():
    """Display and handle user profile page"""
    st.header(get_text("Profile", st.session_state.language))
    
    # Get existing profile data
    existing_profile = get_user_profile(st.session_state.user_id)
    
    with st.form("profile_form"):
        st.subheader(get_text("Personal Information", st.session_state.language))
        
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input(
                get_text("Full Name", st.session_state.language),
                value=existing_profile.get('name', '') if existing_profile else '',
                placeholder="Enter your full name"
            )
            
            email = st.text_input(
                get_text("Email Address", st.session_state.language),
                value=existing_profile.get('email', '') if existing_profile else '',
                placeholder="your.email@example.com"
            )
            
            phone = st.text_input(
                get_text("Phone Number", st.session_state.language),
                value=existing_profile.get('phone', '') if existing_profile else '',
                placeholder="+1 (555) 123-4567"
            )
        
        with col2:
            location = st.text_input(
                get_text("Location", st.session_state.language),
                value=existing_profile.get('location', '') if existing_profile else '',
                placeholder="City, State/Country"
            )
            
            education = st.text_input(
                get_text("Education", st.session_state.language),
                value=existing_profile.get('education', '') if existing_profile else '',
                placeholder="Bachelor's in Computer Science"
            )
            
            experience_years = st.number_input(
                get_text("Years of Experience", st.session_state.language),
                min_value=0,
                max_value=50,
                value=existing_profile.get('experience_years', 0) if existing_profile else 0,
                help="Enter 0 if you're a fresh graduate"
            )
        
        st.subheader("Professional Details")
        
        skills = st.text_area(
            get_text("Skills", st.session_state.language),
            value=existing_profile.get('skills', '') if existing_profile else '',
            placeholder="Python, JavaScript, SQL, Project Management, Communication (separate with commas)",
            help="Enter your technical and soft skills, separated by commas"
        )
        
        interests = st.text_area(
            get_text("Interests", st.session_state.language),
            value=existing_profile.get('interests', '') if existing_profile else '',
            placeholder="Machine Learning, Web Development, Data Analysis",
            help="What areas are you passionate about or want to explore?"
        )
        
        # Form submission
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            submitted = st.form_submit_button(
                get_text("Save", st.session_state.language),
                type="primary",
                use_container_width=True
            )
        
        if submitted:
            # Validation
            errors = []
            if not name.strip():
                errors.append("Name is required")
            if not email.strip():
                errors.append("Email is required")
            elif '@' not in email:
                errors.append("Please enter a valid email address")
            
            if errors:
                for error in errors:
                    st.error(error)
            else:
                # Save profile
                profile_data = {
                    'name': name.strip(),
                    'email': email.strip(),
                    'phone': phone.strip(),
                    'location': location.strip(),
                    'skills': skills.strip(),
                    'education': education.strip(),
                    'experience_years': experience_years,
                    'interests': interests.strip()
                }
                
                save_user_profile(st.session_state.user_id, profile_data)
                st.success("✅ Profile saved successfully!")
                
                # Show next steps
                st.info("Great! Now you can get personalized career suggestions.")
                if st.button("Get Career Suggestions", type="secondary"):
                    st.session_state.current_page = 'Career Suggestions'
                    st.rerun()
    
    # Profile completeness indicator
    if existing_profile:
        st.divider()
        st.subheader("Profile Completeness")
        
        required_fields = ['name', 'email', 'skills', 'education']
        completed_fields = sum(1 for field in required_fields if existing_profile.get(field))
        completeness = (completed_fields / len(required_fields)) * 100
        
        st.progress(completeness / 100)
        st.write(f"Your profile is {completeness:.0f}% complete")
        
        if completeness < 100:
            missing_fields = [field.replace('_', ' ').title() for field in required_fields 
                            if not existing_profile.get(field)]
            st.warning(f"Missing: {', '.join(missing_fields)}")
        
        # Profile tips
        st.subheader("💡 Profile Tips")
        tips = [
            "Include both technical and soft skills to get better career matches",
            "Be specific about your interests to receive more targeted suggestions",
            "Update your profile regularly as you gain new skills and experience",
            "Add location information to get location-specific career advice"
        ]
        
        for tip in tips:
            st.write(f"• {tip}")
