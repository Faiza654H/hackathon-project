import streamlit as st
import sqlite3
from utils.database import init_database, get_user_profile
from utils.translations import get_text
from pages import profile, career_suggestions, resume_builder, interview_prep, settings

# Page configuration
st.set_page_config(
    page_title="AI Career Companion",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_database()

# Initialize session state
if 'user_id' not in st.session_state:
    st.session_state.user_id = 1
if 'language' not in st.session_state:
    st.session_state.language = 'en'
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Home'

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    background: linear-gradient(90deg, #2E86AB 0%, #A23B72 100%);
    padding: 1rem;
    border-radius: 10px;
    margin-bottom: 2rem;
    text-align: center;
    color: white;
}
.metric-card {
    background: white;
    padding: 1rem;
    border-radius: 10px;
    border: 1px solid #e0e0e0;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
.career-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 1.5rem;
    border-radius: 15px;
    margin: 1rem 0;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
.skill-gap {
    background: #fff3cd;
    border: 1px solid #ffeaa7;
    padding: 0.75rem;
    border-radius: 8px;
    margin: 0.5rem 0;
}
.roadmap-item {
    background: #e3f2fd;
    border-left: 4px solid #2196f3;
    padding: 1rem;
    margin: 0.5rem 0;
    border-radius: 0 8px 8px 0;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🎯 AI Career Companion</h1>
    <p>Your intelligent guide to career success</p>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.title("Navigation")
    
    # Language toggle
    language = st.selectbox(
        "Language / भाषा",
        options=['en', 'hi'],
        format_func=lambda x: "English" if x == 'en' else "हिंदी",
        key='language_selector'
    )
    if language != st.session_state.language:
        st.session_state.language = language
        st.rerun()
    
    st.divider()
    
    # Navigation menu
    pages = {
        'Home': '🏠',
        'Profile': '👤',
        'Career Suggestions': '🎯',
        'Resume Builder': '📄',
        'Interview Prep': '💼',
        'Settings': '⚙️'
    }
    
    for page, icon in pages.items():
        if st.button(f"{icon} {get_text(page, st.session_state.language)}", 
                    key=f"nav_{page}", 
                    use_container_width=True):
            st.session_state.current_page = page
            st.rerun()

# Main content area
def show_home():
    st.header(get_text("Welcome to AI Career Companion", st.session_state.language))
    
    # Get user profile to show personalized dashboard
    user_profile = get_user_profile(st.session_state.user_id)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🎯 Career Guidance</h3>
            <p>Get personalized career recommendations based on your skills and interests</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>📄 Resume Builder</h3>
            <p>Create professional resumes tailored to your target roles</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>💼 Interview Prep</h3>
            <p>Practice with role-specific interview questions and answers</p>
        </div>
        """, unsafe_allow_html=True)
    
    if user_profile:
        st.subheader(f"Welcome back, {user_profile.get('name', 'User')}!")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Skills", len(user_profile.get('skills', '').split(',')) if user_profile.get('skills') else 0)
        with col2:
            st.metric("Education", user_profile.get('education', 'Not set'))
        with col3:
            st.metric("Experience", f"{user_profile.get('experience_years', 0)} years")
        with col4:
            st.metric("Location", user_profile.get('location', 'Not set'))
        
        # Quick actions
        st.subheader("Quick Actions")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🎯 Get Career Suggestions", use_container_width=True):
                st.session_state.current_page = 'Career Suggestions'
                st.rerun()
        
        with col2:
            if st.button("📄 Build Resume", use_container_width=True):
                st.session_state.current_page = 'Resume Builder'
                st.rerun()
        
        with col3:
            if st.button("💼 Practice Interview", use_container_width=True):
                st.session_state.current_page = 'Interview Prep'
                st.rerun()
    else:
        st.info("Please complete your profile to get personalized recommendations!")
        if st.button("Complete Profile", type="primary"):
            st.session_state.current_page = 'Profile'
            st.rerun()

# Route to appropriate page
if st.session_state.current_page == 'Home':
    show_home()
elif st.session_state.current_page == 'Profile':
    profile.show_profile()
elif st.session_state.current_page == 'Career Suggestions':
    career_suggestions.show_career_suggestions()
elif st.session_state.current_page == 'Resume Builder':
    resume_builder.show_resume_builder()
elif st.session_state.current_page == 'Interview Prep':
    interview_prep.show_interview_prep()
elif st.session_state.current_page == 'Settings':
    settings.show_settings()
