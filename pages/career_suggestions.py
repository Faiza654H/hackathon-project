import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.database import get_user_profile, save_career_suggestions
from utils.career_advisor import CareerAdvisor
from utils.translations import get_text

def show_career_suggestions():
    """Display career suggestions page"""
    st.header(get_text("Career Suggestions", st.session_state.language))
    
    # Check if user has a complete profile
    user_profile = get_user_profile(st.session_state.user_id)
    if not user_profile or not user_profile.get('skills'):
        st.warning("Please complete your profile first to get personalized career suggestions.")
        if st.button("Complete Profile"):
            st.session_state.current_page = 'Profile'
            st.rerun()
        return
    
    # Initialize career advisor
    advisor = CareerAdvisor()
    
    # Generate suggestions if not already in session state
    if 'career_suggestions' not in st.session_state:
        with st.spinner("Analyzing your profile and generating career suggestions..."):
            suggestions = advisor.generate_career_suggestions(user_profile)
            st.session_state.career_suggestions = suggestions
            # Save to database
            save_career_suggestions(st.session_state.user_id, suggestions)
    
    suggestions = st.session_state.career_suggestions
    
    # Display career matches
    st.subheader(get_text("Your Career Matches", st.session_state.language))
    
    for i, suggestion in enumerate(suggestions):
        with st.container():
            st.markdown(f"""
            <div class="career-card">
                <h3>{suggestion['title']}</h3>
                <p>{suggestion['description']}</p>
                <div style="display: flex; justify-content: space-between; margin-top: 1rem;">
                    <span><strong>Match:</strong> {suggestion['fit_percentage']:.0f}%</span>
                    <span><strong>Growth:</strong> {suggestion['growth_rate']}</span>
                    <span><strong>Salary:</strong> {suggestion['salary_range']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Expandable details
            with st.expander(f"View Details for {suggestion['title']}", expanded=(i == 0)):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Key Skills Required")
                    for skill in suggestion['key_skills']:
                        st.write(f"• {skill}")
                    
                    st.subheader("Target Industries")
                    for industry in suggestion['industries']:
                        st.write(f"• {industry}")
                
                with col2:
                    st.subheader(get_text("Skill Gaps", st.session_state.language))
                    if suggestion['skill_gaps']:
                        for gap in suggestion['skill_gaps']:
                            st.markdown(f"""
                            <div class="skill-gap">
                                <strong>{gap}</strong>
                                <br><small>Recommended to learn for this role</small>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.success("🎉 You have all the required skills!")
                
                # Learning roadmap
                st.subheader(get_text("Learning Roadmap", st.session_state.language))
                roadmap = suggestion['roadmap']
                
                tab1, tab2, tab3 = st.tabs(["30 Days", "60 Days", "90 Days"])
                
                with tab1:
                    st.write("**First Month Goals:**")
                    for item in roadmap['30_days']:
                        st.markdown(f"""
                        <div class="roadmap-item">
                            {item}
                        </div>
                        """, unsafe_allow_html=True)
                
                with tab2:
                    st.write("**Second Month Goals:**")
                    for item in roadmap['60_days']:
                        st.markdown(f"""
                        <div class="roadmap-item">
                            {item}
                        </div>
                        """, unsafe_allow_html=True)
                
                with tab3:
                    st.write("**Third Month Goals:**")
                    for item in roadmap['90_days']:
                        st.markdown(f"""
                        <div class="roadmap-item">
                            {item}
                        </div>
                        """, unsafe_allow_html=True)
    
    # Visualizations
    st.divider()
    st.subheader("Career Match Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Fit percentage chart
        careers = [s['title'] for s in suggestions]
        fit_scores = [s['fit_percentage'] for s in suggestions]
        
        fig = px.bar(
            x=careers,
            y=fit_scores,
            title="Career Fit Scores",
            labels={'x': 'Career Path', 'y': 'Fit Percentage'},
            color=fit_scores,
            color_continuous_scale='viridis'
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Skills gap analysis
        total_gaps = [len(s['skill_gaps']) for s in suggestions]
        
        fig = px.pie(
            values=total_gaps,
            names=careers,
            title="Skill Gaps by Career"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Action buttons
    st.divider()
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🔄 Regenerate Suggestions", use_container_width=True):
            if 'career_suggestions' in st.session_state:
                del st.session_state.career_suggestions
            st.rerun()
    
    with col2:
        if st.button("📄 Build Resume", use_container_width=True):
            st.session_state.current_page = 'Resume Builder'
            st.rerun()
    
    with col3:
        if st.button("💼 Interview Prep", use_container_width=True):
            st.session_state.current_page = 'Interview Prep'
            st.rerun()
    
    with col4:
        if st.button("📊 View History", use_container_width=True):
            st.session_state.current_page = 'Settings'
            st.rerun()
    
    # Feedback section
    st.divider()
    st.subheader("How helpful were these suggestions?")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("👍 Very Helpful", use_container_width=True):
            save_career_suggestions(st.session_state.user_id, suggestions, "very_helpful")
            st.success("Thank you for your feedback!")
    with col2:
        if st.button("👌 Somewhat Helpful", use_container_width=True):
            save_career_suggestions(st.session_state.user_id, suggestions, "somewhat_helpful")
            st.success("Thank you for your feedback!")
    with col3:
        if st.button("👎 Not Helpful", use_container_width=True):
            save_career_suggestions(st.session_state.user_id, suggestions, "not_helpful")
            st.success("Thank you for your feedback! We'll work to improve our suggestions.")
