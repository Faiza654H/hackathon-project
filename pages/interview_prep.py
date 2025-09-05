import streamlit as st
from utils.database import get_user_profile, save_interview_session
from utils.interview_prep import InterviewPrep
from utils.translations import get_text
import random

def show_interview_prep():
    """Display interview preparation page"""
    st.header(get_text("Interview Prep", st.session_state.language))
    
    # Check if user has career suggestions
    if 'career_suggestions' not in st.session_state:
        st.warning("Please get your career suggestions first to receive targeted interview preparation.")
        if st.button("Get Career Suggestions"):
            st.session_state.current_page = 'Career Suggestions'
            st.rerun()
        return
    
    # Initialize interview prep
    interview_prep = InterviewPrep()
    
    # Role selection
    st.subheader("Select Target Role")
    career_suggestions = st.session_state.career_suggestions
    available_roles = [career['title'] for career in career_suggestions]
    
    # Add generic option
    available_roles.append("General Interview Prep")
    
    selected_role = st.selectbox(
        "Choose the role you want to prepare for:",
        options=available_roles,
        help="Select a specific role for targeted questions, or choose general prep"
    )
    
    # Generate questions based on selected role
    if selected_role != "General Interview Prep":
        role_for_prep = selected_role
    else:
        role_for_prep = "General"
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.subheader("Prep Options")
        
        num_questions = st.slider(
            "Number of Questions",
            min_value=5,
            max_value=15,
            value=7,
            help="Select how many questions you want to practice"
        )
        
        if st.button("🎯 Generate Questions", type="primary", use_container_width=True):
            with st.spinner("Generating interview questions..."):
                questions = interview_prep.generate_interview_questions(role_for_prep, num_questions)
                st.session_state.interview_questions = questions
                
                # Save to database
                save_interview_session(st.session_state.user_id, selected_role, questions)
                
                st.success(f"Generated {len(questions)} questions for {selected_role}!")
        
        st.divider()
        
        # Quick tips
        st.subheader("🚀 Quick Tips")
        st.write("• Practice out loud")
        st.write("• Use the STAR method")
        st.write("• Research the company")
        st.write("• Prepare questions to ask")
        
    with col1:
        st.subheader(get_text("Practice Questions", st.session_state.language))
        
        # Display questions if generated
        if 'interview_questions' in st.session_state:
            questions = st.session_state.interview_questions
            
            for i, q in enumerate(questions, 1):
                with st.expander(f"Question {i}: {q['question']}", expanded=(i == 1)):
                    # Question details
                    col_a, col_b = st.columns([3, 1])
                    with col_a:
                        st.write(f"**Question:** {q['question']}")
                    with col_b:
                        question_type = q['type'].title()
                        if question_type == 'General':
                            st.info(f"📋 {question_type}")
                        elif question_type == 'Technical':
                            st.warning(f"⚙️ {question_type}")
                        else:
                            st.success(f"🧠 {question_type}")
                    
                    # Sample answer
                    st.subheader(get_text("Sample Answer", st.session_state.language))
                    st.write(q['sample_answer'])
                    
                    # Practice area
                    st.subheader("Practice Your Answer")
                    user_answer = st.text_area(
                        "Write or outline your answer:",
                        key=f"answer_{i}",
                        height=100,
                        placeholder="Practice your response here..."
                    )
                    
                    if user_answer:
                        st.info("💡 Tip: Practice saying this answer out loud!")
        else:
            st.info("Click 'Generate Questions' to start practicing!")
    
    # Interview tips section
    st.divider()
    st.subheader(get_text("Interview Tips", st.session_state.language))
    
    tab1, tab2, tab3, tab4 = st.tabs(["General Tips", "Role-Specific", "Salary Negotiation", "Common Mistakes"])
    
    with tab1:
        tips = interview_prep.get_interview_tips("General")
        for tip in tips[:8]:  # Show first 8 general tips
            st.write(f"• {tip}")
    
    with tab2:
        if selected_role != "General Interview Prep":
            role_tips = interview_prep.get_interview_tips(selected_role)
            st.write(f"**Specific tips for {selected_role}:**")
            for tip in role_tips[-4:]:  # Show role-specific tips
                st.write(f"• {tip}")
        else:
            st.write("Select a specific role to see targeted tips.")
    
    with tab3:
        salary_tips = interview_prep.get_salary_negotiation_tips()
        for tip in salary_tips:
            st.write(f"• {tip}")
    
    with tab4:
        mistakes = interview_prep.get_common_mistakes()
        for mistake in mistakes:
            st.write(f"• {mistake}")
    
    # Mock interview simulator
    st.divider()
    st.subheader("🎭 Mock Interview Simulator")
    
    if st.button("Start Mock Interview", type="secondary"):
        if 'interview_questions' in st.session_state:
            # Select 3 random questions for quick practice
            practice_questions = random.sample(st.session_state.interview_questions, 
                                             min(3, len(st.session_state.interview_questions)))
            
            st.subheader("Quick Mock Interview (3 Questions)")
            st.write("Answer each question as if you're in a real interview:")
            
            for i, q in enumerate(practice_questions, 1):
                st.write(f"**Question {i}:** {q['question']}")
                
                # Timer simulation (just visual)
                st.write("⏱️ Take 2-3 minutes to think and respond")
                
                mock_answer = st.text_area(
                    f"Your answer to question {i}:",
                    key=f"mock_{i}",
                    height=80
                )
                
                if mock_answer:
                    st.success("✅ Answer recorded!")
                
                st.divider()
            
            st.write("🎉 Mock interview complete! Review your answers and compare with sample responses above.")
        else:
            st.warning("Please generate questions first!")
    
    # Additional resources
    st.divider()
    st.subheader("📚 Additional Resources")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📖 Research Areas**
        • Company history and mission
        • Recent news and developments
        • Company culture and values
        • Team structure and roles
        """)
    
    with col2:
        st.markdown("""
        **🎯 STAR Method**
        • **S**ituation: Set the context
        • **T**ask: Describe your responsibility
        • **A**ction: Explain what you did
        • **R**esult: Share the outcome
        """)
    
    with col3:
        st.markdown("""
        **❓ Questions to Ask**
        • What does success look like in this role?
        • What are the biggest challenges facing the team?
        • How does this role contribute to company goals?
        • What opportunities exist for growth?
        """)
    
    # Progress tracking
    if 'interview_questions' in st.session_state:
        st.divider()
        st.subheader("📈 Practice Progress")
        
        # Count how many questions have been answered
        answered_count = 0
        total_questions = len(st.session_state.interview_questions)
        
        for i in range(1, total_questions + 1):
            if f"answer_{i}" in st.session_state and st.session_state[f"answer_{i}"].strip():
                answered_count += 1
        
        progress = answered_count / total_questions if total_questions > 0 else 0
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Questions Practiced", answered_count, f"out of {total_questions}")
        with col2:
            st.metric("Completion", f"{progress:.0%}", "")
        with col3:
            if progress >= 0.8:
                st.success("🎉 Great job practicing!")
            elif progress >= 0.5:
                st.warning("⚡ Keep practicing!")
            else:
                st.info("🎯 Start practicing answers!")
        
        st.progress(progress)
