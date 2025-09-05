import random
from datetime import datetime, timedelta

class CareerAdvisor:
    def __init__(self):
        self.career_paths = {
            'Software Engineer': {
                'description': 'Design and develop software applications and systems',
                'avg_salary': '$75,000 - $150,000',
                'growth_rate': '22%',
                'key_skills': ['Python', 'JavaScript', 'SQL', 'Git', 'Problem Solving'],
                'industries': ['Technology', 'Finance', 'Healthcare', 'E-commerce']
            },
            'Data Scientist': {
                'description': 'Analyze complex data to help organizations make informed decisions',
                'avg_salary': '$85,000 - $165,000',
                'growth_rate': '31%',
                'key_skills': ['Python', 'R', 'Machine Learning', 'Statistics', 'SQL'],
                'industries': ['Technology', 'Finance', 'Healthcare', 'Consulting']
            },
            'Product Manager': {
                'description': 'Lead product development from conception to launch',
                'avg_salary': '$90,000 - $180,000',
                'growth_rate': '19%',
                'key_skills': ['Strategic Planning', 'Communication', 'Analytics', 'Leadership'],
                'industries': ['Technology', 'Consumer Goods', 'Healthcare', 'Finance']
            },
            'UX Designer': {
                'description': 'Create user-friendly interfaces and experiences',
                'avg_salary': '$60,000 - $120,000',
                'growth_rate': '13%',
                'key_skills': ['Design Thinking', 'Prototyping', 'User Research', 'Figma', 'HTML/CSS'],
                'industries': ['Technology', 'Digital Agencies', 'E-commerce', 'Media']
            },
            'Digital Marketing Specialist': {
                'description': 'Develop and implement online marketing strategies',
                'avg_salary': '$45,000 - $85,000',
                'growth_rate': '10%',
                'key_skills': ['SEO/SEM', 'Content Marketing', 'Analytics', 'Social Media', 'PPC'],
                'industries': ['Marketing Agencies', 'E-commerce', 'Technology', 'Retail']
            },
            'Cybersecurity Analyst': {
                'description': 'Protect organizations from digital threats and security breaches',
                'avg_salary': '$70,000 - $140,000',
                'growth_rate': '31%',
                'key_skills': ['Network Security', 'Risk Assessment', 'Incident Response', 'Compliance'],
                'industries': ['Technology', 'Finance', 'Government', 'Healthcare']
            }
        }
        
        self.skill_categories = {
            'Technical': ['Python', 'JavaScript', 'SQL', 'HTML/CSS', 'Git', 'Linux', 'AWS', 'Docker'],
            'Analytical': ['Data Analysis', 'Statistics', 'Machine Learning', 'R', 'Excel', 'Tableau'],
            'Creative': ['Design Thinking', 'Prototyping', 'Adobe Creative Suite', 'Figma', 'Wireframing'],
            'Business': ['Strategic Planning', 'Project Management', 'Communication', 'Leadership', 'Analytics'],
            'Marketing': ['SEO/SEM', 'Content Marketing', 'Social Media', 'PPC', 'Email Marketing'],
            'Security': ['Network Security', 'Penetration Testing', 'Risk Assessment', 'Compliance', 'Incident Response']
        }

    def analyze_profile_fit(self, user_skills, career_skills):
        """Calculate how well user skills match career requirements"""
        if not user_skills:
            return 0
        
        user_skills_list = [skill.strip().lower() for skill in user_skills.split(',')]
        career_skills_lower = [skill.lower() for skill in career_skills]
        
        matching_skills = len(set(user_skills_list) & set(career_skills_lower))
        total_required = len(career_skills_lower)
        
        return (matching_skills / total_required) * 100 if total_required > 0 else 0

    def identify_skill_gaps(self, user_skills, career_skills):
        """Identify missing skills for a career path"""
        if not user_skills:
            return career_skills
        
        user_skills_list = [skill.strip().lower() for skill in user_skills.split(',')]
        career_skills_lower = [skill.lower() for skill in career_skills]
        
        gaps = []
        for skill in career_skills:
            if skill.lower() not in user_skills_list:
                gaps.append(skill)
        
        return gaps

    def generate_career_suggestions(self, user_profile):
        """Generate personalized career suggestions"""
        user_skills = user_profile.get('skills', '')
        user_interests = user_profile.get('interests', '')
        experience_years = user_profile.get('experience_years', 0)
        
        suggestions = []
        
        # Score each career path
        career_scores = []
        for career_name, career_info in self.career_paths.items():
            fit_score = self.analyze_profile_fit(user_skills, career_info['key_skills'])
            
            # Bonus points for interests alignment
            if user_interests:
                interest_keywords = user_interests.lower().split()
                career_keywords = (career_info['description'] + ' ' + ' '.join(career_info['industries'])).lower()
                interest_boost = sum(5 for keyword in interest_keywords if keyword in career_keywords)
                fit_score += interest_boost
            
            career_scores.append((career_name, fit_score, career_info))
        
        # Sort by fit score and take top 3
        career_scores.sort(key=lambda x: x[1], reverse=True)
        top_careers = career_scores[:3]
        
        for career_name, fit_score, career_info in top_careers:
            skill_gaps = self.identify_skill_gaps(user_skills, career_info['key_skills'])
            roadmap = self.generate_learning_roadmap(skill_gaps, experience_years)
            
            suggestion = {
                'title': career_name,
                'description': career_info['description'],
                'fit_percentage': min(fit_score, 95),  # Cap at 95% for realism
                'salary_range': career_info['avg_salary'],
                'growth_rate': career_info['growth_rate'],
                'key_skills': career_info['key_skills'],
                'skill_gaps': skill_gaps,
                'industries': career_info['industries'],
                'roadmap': roadmap
            }
            suggestions.append(suggestion)
        
        return suggestions

    def generate_learning_roadmap(self, skill_gaps, experience_years):
        """Generate a 30/60/90-day learning roadmap"""
        if not skill_gaps:
            return {
                '30_days': ['Review and strengthen existing skills', 'Build portfolio projects'],
                '60_days': ['Seek advanced certifications', 'Network with industry professionals'],
                '90_days': ['Apply for target positions', 'Consider leadership opportunities']
            }
        
        # Prioritize skills based on complexity and user experience
        beginner_skills = []
        intermediate_skills = []
        advanced_skills = []
        
        for skill in skill_gaps:
            # Simple heuristic for skill categorization
            if any(word in skill.lower() for word in ['basic', 'fundamentals', 'introduction']):
                beginner_skills.append(skill)
            elif any(word in skill.lower() for word in ['advanced', 'expert', 'architecture', 'leadership']):
                advanced_skills.append(skill)
            else:
                intermediate_skills.append(skill)
        
        # If no clear categorization, distribute evenly
        if not (beginner_skills or intermediate_skills or advanced_skills):
            third = len(skill_gaps) // 3
            beginner_skills = skill_gaps[:third + 1]
            intermediate_skills = skill_gaps[third + 1:2 * third + 1]
            advanced_skills = skill_gaps[2 * third + 1:]
        
        roadmap = {
            '30_days': [],
            '60_days': [],
            '90_days': []
        }
        
        # 30-day plan: Foundation skills
        if beginner_skills:
            roadmap['30_days'].extend([f"Learn {skill}" for skill in beginner_skills[:3]])
        if intermediate_skills and len(roadmap['30_days']) < 3:
            roadmap['30_days'].extend([f"Start with {skill}" for skill in intermediate_skills[:2]])
        
        roadmap['30_days'].extend([
            "Complete online tutorials and courses",
            "Join relevant online communities",
            "Set up practice environment"
        ])
        
        # 60-day plan: Intermediate skills and practice
        if intermediate_skills:
            roadmap['60_days'].extend([f"Master {skill}" for skill in intermediate_skills[:3]])
        if advanced_skills and len(roadmap['60_days']) < 2:
            roadmap['60_days'].extend([f"Begin learning {skill}" for skill in advanced_skills[:1]])
        
        roadmap['60_days'].extend([
            "Build practical projects using new skills",
            "Seek mentorship or join study groups",
            "Attend industry webinars and workshops"
        ])
        
        # 90-day plan: Advanced skills and application
        if advanced_skills:
            roadmap['90_days'].extend([f"Develop expertise in {skill}" for skill in advanced_skills[:2]])
        
        roadmap['90_days'].extend([
            "Complete certification programs",
            "Contribute to open source projects",
            "Network with professionals in the field",
            "Update resume and LinkedIn profile",
            "Start applying for relevant positions"
        ])
        
        return roadmap

    def get_skill_recommendations(self, current_skills, target_career):
        """Get specific skill recommendations for a target career"""
        if target_career not in self.career_paths:
            return []
        
        required_skills = self.career_paths[target_career]['key_skills']
        skill_gaps = self.identify_skill_gaps(current_skills, required_skills)
        
        recommendations = []
        for skill in skill_gaps:
            # Find learning resources (mock data)
            resources = self.get_learning_resources(skill)
            recommendations.append({
                'skill': skill,
                'priority': 'High' if skill in required_skills[:3] else 'Medium',
                'resources': resources
            })
        
        return recommendations

    def get_learning_resources(self, skill):
        """Get mock learning resources for a skill"""
        resources = {
            'online_courses': [
                f"{skill} Fundamentals Course",
                f"Advanced {skill} Certification"
            ],
            'books': [
                f"Mastering {skill}",
                f"{skill} Best Practices"
            ],
            'practice': [
                f"{skill} Practice Platform",
                f"Real-world {skill} Projects"
            ]
        }
        return resources
