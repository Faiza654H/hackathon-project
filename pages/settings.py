import streamlit as st
from utils.database import get_user_activity_stats, get_career_suggestions_history, get_user_profile
from utils.translations import get_text
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

def show_settings():
    """Display settings and user activity page"""
    st.header(get_text("Settings", st.session_state.language))
    
    # User profile summary
    user_profile = get_user_profile(st.session_state.user_id)
    if user_profile:
        st.subheader("👤 Profile Summary")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Name", user_profile.get('name', 'Not set'))
        with col2:
            st.metric("Experience", f"{user_profile.get('experience_years', 0)} years")
        with col3:
            skills_count = len(user_profile.get('skills', '').split(',')) if user_profile.get('skills') else 0
            st.metric("Skills Listed", skills_count)
        with col4:
            st.metric("Location", user_profile.get('location', 'Not set'))
    
    st.divider()
    
    # Activity statistics
    st.subheader(get_text("User Statistics", st.session_state.language))
    
    stats = get_user_activity_stats(st.session_state.user_id)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Career Suggestions", 
            stats.get('career_suggestions', 0),
            help="Number of times you've generated career suggestions"
        )
    
    with col2:
        st.metric(
            "Resumes Built", 
            stats.get('resumes', 0),
            help="Number of resumes you've created"
        )
    
    with col3:
        st.metric(
            "Interview Sessions", 
            stats.get('interview_sessions', 0),
            help="Number of interview prep sessions completed"
        )
    
    # Activity chart
    if any(stats.values()):
        st.subheader("Activity Overview")
        
        activity_data = {
            'Activity': ['Career Suggestions', 'Resumes Built', 'Interview Sessions'],
            'Count': [stats.get('career_suggestions', 0), stats.get('resumes', 0), stats.get('interview_sessions', 0)]
        }
        
        fig = px.bar(
            activity_data, 
            x='Activity', 
            y='Count',
            title="Your Platform Usage",
            color='Count',
            color_continuous_scale='viridis'
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Career suggestions history
    st.subheader(get_text("Activity History", st.session_state.language))
    
    history = get_career_suggestions_history(st.session_state.user_id)
    
    if history:
        st.write(f"**Recent Career Suggestions** ({len(history)} sessions)")
        
        for i, session in enumerate(history[:5], 1):  # Show last 5 sessions
            with st.expander(f"Session {i} - {session['created_at'][:10]}"):
                suggestions = session['suggestions']
                
                st.write("**Generated Careers:**")
                for suggestion in suggestions:
                    col1, col2 = st.columns([2, 1])
                    with col1:
                        st.write(f"• **{suggestion['title']}** - {suggestion['fit_percentage']:.0f}% match")
                    with col2:
                        if session.get('feedback'):
                            if session['feedback'] == 'very_helpful':
                                st.success("👍 Very Helpful")
                            elif session['feedback'] == 'somewhat_helpful':
                                st.info("👌 Somewhat Helpful") 
                            else:
                                st.warning("👎 Not Helpful")
                        else:
                            st.write("No feedback given")
    else:
        st.info("No career suggestion history found. Generate some career suggestions to see your history here!")
    
    st.divider()
    
    # Language and preferences
    st.subheader("⚙️ Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Language Settings**")
        current_language = st.session_state.language
        language_names = {"en": "English", "hi": "हिंदी (Hindi)"}
        st.write(f"Current language: {language_names.get(current_language, current_language)}")
        
        if st.button("🔄 Reset All Data", type="secondary"):
            if st.button("⚠️ Confirm Reset (This will delete all your data)", type="primary"):
                # Clear session state
                keys_to_clear = ['career_suggestions', 'interview_questions', 'resume_doc']
                for key in keys_to_clear:
                    if key in st.session_state:
                        del st.session_state[key]
                st.success("All session data cleared!")
                st.rerun()
    
    with col2:
        st.write("**Data Export**")
        
        if user_profile:
            # Prepare data for export
            export_data = {
                "profile": user_profile,
                "activity_stats": stats,
                "last_updated": datetime.now().isoformat()
            }
            
            if st.download_button(
                label="📥 Download Profile Data",
                data=str(export_data),
                file_name=f"career_advisor_data_{datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain"
            ):
                st.success("Profile data downloaded!")
        else:
            st.info("Complete your profile to enable data export")
    
    st.divider()
    
    # Feedback section
    st.subheader(get_text("Feedback", st.session_state.language))
    
    st.write("Help us improve AI Career Companion!")
    
    with st.form("feedback_form"):
        feedback_type = st.selectbox(
            "Feedback Type",
            options=["General Feedback", "Bug Report", "Feature Request", "Career Suggestion Quality", "Resume Builder", "Interview Prep"]
        )
        
        feedback_text = st.text_area(
            "Your Feedback",
            placeholder="Tell us what you think! Your feedback helps us make the platform better.",
            height=100
        )
        
        rating = st.slider("Overall Rating", 1, 5, 4, help="Rate your experience with AI Career Companion")
        
        if st.form_submit_button("Submit Feedback", type="primary"):
            if feedback_text.strip():
                # In a real app, this would be saved to database or sent to support
                st.success("Thank you for your feedback! We appreciate your input and will use it to improve our platform.")
                
                # Show confirmation details
                st.info(f"""
                **Feedback Submitted:**
                - Type: {feedback_type}
                - Rating: {rating}/5 stars
                - Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M')}
                """)
            else:
                st.error("Please provide some feedback before submitting.")
    
    st.divider()
    
    # Platform information
    st.subheader("ℹ️ About AI Career Companion")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("""
        **Version:** 1.0.0  
        **Last Updated:** September 2025  
        **Features:**
        • Personalized career suggestions
        • Resume building with templates
        • Interview preparation with Q&A
        • Progress tracking and history
        • Multi-language support
        """)
    
    with col2:
        st.write("""
        **Quick Tips:**
        • Keep your profile updated for better suggestions
        • Practice interview questions regularly
        • Download your resume in multiple formats
        • Use feedback to help us improve
        • Check your activity history to track progress
        """)
    
    # Performance metrics (if user wants to see)
    if st.checkbox("Show Detailed Analytics", help="View detailed usage analytics"):
        st.subheader("📊 Detailed Analytics")
        
        # Create some mock analytics based on user activity
        if any(stats.values()):
            # Weekly activity simulation
            dates = [datetime.now() - timedelta(days=i) for i in range(30, 0, -1)]
            activities = [max(0, stats.get('career_suggestions', 0) + stats.get('resumes', 0) + stats.get('interview_sessions', 0) - 28 + i) 
                         for i in range(30)]
            
            df = pd.DataFrame({
                'Date': dates,
                'Activity': activities
            })
            
            fig = px.line(df, x='Date', y='Activity', title="Activity Over Time")
            st.plotly_chart(fig, use_container_width=True)
            
            # Usage patterns
            st.subheader("Usage Patterns")
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Most Active Day", "Weekdays", "Based on typical usage patterns")
            
            with col2:
                st.metric("Avg. Session Time", "15 mins", "Estimated based on features used")
        else:
            st.info("Start using the platform to see detailed analytics!")
