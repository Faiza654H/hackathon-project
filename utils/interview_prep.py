import random
from datetime import datetime

class InterviewPrep:
    def __init__(self):
        self.question_bank = {
            'Software Engineer': {
                'technical': [
                    "Explain the difference between SQL and NoSQL databases.",
                    "What is the time complexity of common sorting algorithms?",
                    "How do you handle version control in your projects?",
                    "Explain the concept of object-oriented programming.",
                    "What are the principles of RESTful API design?",
                    "How do you debug a program that's running slowly?",
                    "Explain the difference between stack and queue data structures."
                ],
                'behavioral': [
                    "Tell me about a challenging project you worked on.",
                    "How do you handle tight deadlines?",
                    "Describe a time when you had to learn a new technology quickly.",
                    "How do you approach code reviews?",
                    "Tell me about a time you disagreed with a team member.",
                    "How do you stay updated with new technologies?",
                    "Describe your development workflow."
                ]
            },
            'Data Scientist': {
                'technical': [
                    "Explain the bias-variance tradeoff in machine learning.",
                    "How do you handle missing data in a dataset?",
                    "What's the difference between supervised and unsupervised learning?",
                    "Explain overfitting and how to prevent it.",
                    "How do you evaluate the performance of a classification model?",
                    "What is feature engineering and why is it important?",
                    "Explain the difference between correlation and causation."
                ],
                'behavioral': [
                    "Tell me about a data project that didn't go as planned.",
                    "How do you explain complex findings to non-technical stakeholders?",
                    "Describe your approach to exploratory data analysis.",
                    "How do you ensure data quality in your projects?",
                    "Tell me about a time you discovered an interesting insight in data.",
                    "How do you handle conflicting requirements from stakeholders?",
                    "Describe your experience with A/B testing."
                ]
            },
            'Product Manager': {
                'technical': [
                    "How do you prioritize features in a product roadmap?",
                    "Explain how you would measure the success of a new feature.",
                    "What frameworks do you use for product strategy?",
                    "How do you conduct market research for a new product?",
                    "Explain the difference between leading and lagging indicators.",
                    "How do you handle technical debt in product development?",
                    "What's your approach to user story writing?"
                ],
                'behavioral': [
                    "Tell me about a product launch you managed.",
                    "How do you handle conflicting priorities from different teams?",
                    "Describe a time when you had to make a decision with limited data.",
                    "How do you work with engineering teams to deliver products?",
                    "Tell me about a failed product initiative and what you learned.",
                    "How do you gather and incorporate user feedback?",
                    "Describe your experience with cross-functional collaboration."
                ]
            },
            'UX Designer': {
                'technical': [
                    "Walk me through your design process.",
                    "How do you conduct user research?",
                    "Explain the difference between UX and UI design.",
                    "How do you create and test prototypes?",
                    "What tools do you use for design and collaboration?",
                    "How do you ensure accessibility in your designs?",
                    "Explain the concept of design systems."
                ],
                'behavioral': [
                    "Tell me about a design challenge you overcame.",
                    "How do you handle feedback and criticism of your designs?",
                    "Describe a time when you advocated for the user.",
                    "How do you balance user needs with business requirements?",
                    "Tell me about a project where you had to iterate multiple times.",
                    "How do you stay updated with design trends?",
                    "Describe your experience working with developers."
                ]
            },
            'Digital Marketing Specialist': {
                'technical': [
                    "How do you measure the ROI of digital marketing campaigns?",
                    "Explain the difference between SEO and SEM.",
                    "How do you approach keyword research?",
                    "What metrics do you track for social media campaigns?",
                    "How do you optimize email marketing campaigns?",
                    "Explain the customer acquisition funnel.",
                    "How do you use analytics tools to improve performance?"
                ],
                'behavioral': [
                    "Tell me about a successful marketing campaign you managed.",
                    "How do you stay updated with digital marketing trends?",
                    "Describe a time when a campaign didn't perform as expected.",
                    "How do you work with creative teams to develop content?",
                    "Tell me about your experience with budget management.",
                    "How do you approach A/B testing in marketing?",
                    "Describe your experience with marketing automation tools."
                ]
            },
            'Cybersecurity Analyst': {
                'technical': [
                    "How do you conduct a security risk assessment?",
                    "Explain the difference between vulnerability and threat.",
                    "How do you respond to a security incident?",
                    "What are the key components of a security policy?",
                    "How do you stay updated with the latest security threats?",
                    "Explain the concept of defense in depth.",
                    "How do you conduct penetration testing?"
                ],
                'behavioral': [
                    "Tell me about a security incident you handled.",
                    "How do you communicate security risks to management?",
                    "Describe a time when you had to balance security with usability.",
                    "How do you ensure compliance with security regulations?",
                    "Tell me about your experience with security training.",
                    "How do you handle pressure during security emergencies?",
                    "Describe your approach to continuous security monitoring."
                ]
            }
        }
        
        self.general_questions = [
            "Tell me about yourself.",
            "Why are you interested in this position?",
            "What are your greatest strengths?",
            "What areas would you like to improve?",
            "Where do you see yourself in 5 years?",
            "Why are you leaving your current role?",
            "What motivates you in your work?",
            "How do you handle stress and pressure?",
            "What questions do you have for us?"
        ]
    
    def generate_interview_questions(self, role, question_count=7):
        """Generate interview questions for a specific role"""
        questions = []
        
        if role in self.question_bank:
            role_questions = self.question_bank[role]
            
            # Add 2-3 general questions
            general_selected = random.sample(self.general_questions, min(3, len(self.general_questions)))
            for q in general_selected:
                questions.append({
                    'question': q,
                    'type': 'general',
                    'sample_answer': self.get_sample_answer(q, role)
                })
            
            # Add technical questions
            technical_count = min(3, len(role_questions.get('technical', [])))
            if technical_count > 0:
                technical_selected = random.sample(role_questions['technical'], technical_count)
                for q in technical_selected:
                    questions.append({
                        'question': q,
                        'type': 'technical',
                        'sample_answer': self.get_sample_answer(q, role)
                    })
            
            # Add behavioral questions
            behavioral_count = question_count - len(questions)
            if behavioral_count > 0 and role_questions.get('behavioral'):
                behavioral_selected = random.sample(
                    role_questions['behavioral'], 
                    min(behavioral_count, len(role_questions['behavioral']))
                )
                for q in behavioral_selected:
                    questions.append({
                        'question': q,
                        'type': 'behavioral',
                        'sample_answer': self.get_sample_answer(q, role)
                    })
        else:
            # If role not found, use general questions
            selected_general = random.sample(self.general_questions, min(question_count, len(self.general_questions)))
            for q in selected_general:
                questions.append({
                    'question': q,
                    'type': 'general',
                    'sample_answer': self.get_sample_answer(q, role)
                })
        
        return questions[:question_count]
    
    def get_sample_answer(self, question, role):
        """Get a sample answer for a given question"""
        # This is a simplified implementation - in a real app, you'd have more sophisticated answer generation
        
        sample_answers = {
            "Tell me about yourself.": f"I'm a passionate professional with experience in {role.lower()}. I enjoy solving complex problems and am always eager to learn new technologies and methodologies that can help me deliver better results.",
            
            "Why are you interested in this position?": f"I'm excited about this opportunity because it aligns perfectly with my skills in {role.lower()} and my career goals. I'm particularly drawn to the challenges this role presents and the opportunity to contribute to meaningful projects.",
            
            "What are your greatest strengths?": "One of my greatest strengths is my problem-solving ability. I approach challenges systematically, break them down into manageable parts, and work collaboratively with my team to find effective solutions.",
            
            "What areas would you like to improve?": "I'm constantly working on improving my communication skills, particularly when explaining technical concepts to non-technical stakeholders. I've been taking courses and practicing to become more effective in this area.",
            
            "Where do you see yourself in 5 years?": f"In 5 years, I see myself as a senior {role.lower()} who has contributed to significant projects and has mentored junior team members. I'd like to have deepened my expertise and possibly taken on leadership responsibilities.",
        }
        
        # Return specific answer if available, otherwise generate a generic one
        if question in sample_answers:
            return sample_answers[question]
        else:
            return "This is a great question that allows you to demonstrate your knowledge and experience. Structure your answer with specific examples and relate it back to the role requirements."
    
    def get_interview_tips(self, role):
        """Get interview tips specific to a role"""
        general_tips = [
            "Research the company thoroughly before the interview",
            "Prepare specific examples using the STAR method (Situation, Task, Action, Result)",
            "Practice your answers out loud, but don't memorize them word-for-word",
            "Prepare thoughtful questions to ask the interviewer",
            "Dress appropriately for the company culture",
            "Arrive 10-15 minutes early",
            "Bring multiple copies of your resume",
            "Follow up with a thank-you email within 24 hours"
        ]
        
        role_specific_tips = {
            'Software Engineer': [
                "Be prepared to write code on a whiteboard or computer",
                "Review common algorithms and data structures",
                "Be ready to explain your thought process while coding",
                "Prepare to discuss your past projects in technical detail"
            ],
            'Data Scientist': [
                "Be prepared to discuss your approach to data problems",
                "Review statistical concepts and machine learning algorithms",
                "Be ready to explain complex analyses in simple terms",
                "Prepare examples of how you've derived insights from data"
            ],
            'Product Manager': [
                "Prepare to discuss product strategy and prioritization",
                "Be ready to analyze a product or suggest improvements",
                "Practice explaining complex products in simple terms",
                "Show your understanding of user needs and business goals"
            ],
            'UX Designer': [
                "Prepare to present your portfolio and design process",
                "Be ready to discuss design decisions and trade-offs",
                "Practice explaining user research methods",
                "Bring examples of how you've solved design problems"
            ]
        }
        
        tips = general_tips.copy()
        if role in role_specific_tips:
            tips.extend(role_specific_tips[role])
        
        return tips
    
    def get_salary_negotiation_tips(self):
        """Get salary negotiation tips"""
        return [
            "Research market rates for your role and location",
            "Consider the total compensation package, not just base salary",
            "Wait for them to make the first offer if possible",
            "Be prepared to justify your salary expectations",
            "Consider negotiating other benefits if salary is fixed",
            "Be professional and respectful throughout the process",
            "Don't accept or reject immediately - ask for time to consider",
            "Get any offer in writing before making a decision"
        ]
    
    def get_common_mistakes(self):
        """Get common interview mistakes to avoid"""
        return [
            "Not researching the company beforehand",
            "Arriving late or unprepared",
            "Speaking negatively about previous employers",
            "Not having questions for the interviewer",
            "Being too vague in your answers",
            "Not listening carefully to the questions",
            "Focusing only on what you want, not what you can contribute",
            "Not following up after the interview",
            "Lying about your experience or skills",
            "Not preparing for common questions"
        ]
