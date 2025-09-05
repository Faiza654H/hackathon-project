# Simple translation utility for Hindi/English support
# In a real application, you might use a proper translation service

TRANSLATIONS = {
    'en': {
        # Navigation
        'Home': 'Home',
        'Profile': 'Profile',
        'Career Suggestions': 'Career Suggestions',
        'Resume Builder': 'Resume Builder',
        'Interview Prep': 'Interview Prep',
        'Settings': 'Settings',
        
        # Common phrases
        'Welcome to AI Career Companion': 'Welcome to AI Career Companion',
        'Save': 'Save',
        'Generate': 'Generate',
        'Download': 'Download',
        'Back': 'Back',
        'Next': 'Next',
        'Cancel': 'Cancel',
        'Complete Profile': 'Complete Profile',
        'Get Started': 'Get Started',
        
        # Profile page
        'Personal Information': 'Personal Information',
        'Full Name': 'Full Name',
        'Email Address': 'Email Address',
        'Phone Number': 'Phone Number',
        'Location': 'Location',
        'Skills': 'Skills',
        'Education': 'Education',
        'Experience': 'Experience',
        'Interests': 'Interests',
        'Years of Experience': 'Years of Experience',
        
        # Career suggestions
        'Your Career Matches': 'Your Career Matches',
        'Skill Gaps': 'Skill Gaps',
        'Learning Roadmap': 'Learning Roadmap',
        'Salary Range': 'Salary Range',
        'Growth Rate': 'Growth Rate',
        
        # Resume builder
        'Build Your Resume': 'Build Your Resume',
        'Resume Preview': 'Resume Preview',
        'Download Resume': 'Download Resume',
        'Template': 'Template',
        
        # Interview prep
        'Interview Questions': 'Interview Questions',
        'Practice Questions': 'Practice Questions',
        'Sample Answer': 'Sample Answer',
        'Interview Tips': 'Interview Tips',
        
        # Settings
        'Activity History': 'Activity History',
        'User Statistics': 'User Statistics',
        'Feedback': 'Feedback'
    },
    'hi': {
        # Navigation (Hindi translations)
        'Home': 'होम',
        'Profile': 'प्रोफाइल',
        'Career Suggestions': 'करियर सुझाव',
        'Resume Builder': 'रिज्यूमे बिल्डर',
        'Interview Prep': 'इंटरव्यू तैयारी',
        'Settings': 'सेटिंग्स',
        
        # Common phrases
        'Welcome to AI Career Companion': 'AI करियर कंपेनियन में आपका स्वागत है',
        'Save': 'सेव करें',
        'Generate': 'जेनरेट करें',
        'Download': 'डाउनलोड करें',
        'Back': 'वापस',
        'Next': 'आगे',
        'Cancel': 'रद्द करें',
        'Complete Profile': 'प्रोफाइल पूरा करें',
        'Get Started': 'शुरू करें',
        
        # Profile page
        'Personal Information': 'व्यक्तिगत जानकारी',
        'Full Name': 'पूरा नाम',
        'Email Address': 'ईमेल पता',
        'Phone Number': 'फोन नंबर',
        'Location': 'स्थान',
        'Skills': 'कौशल',
        'Education': 'शिक्षा',
        'Experience': 'अनुभव',
        'Interests': 'रुचियां',
        'Years of Experience': 'अनुभव के वर्ष',
        
        # Career suggestions
        'Your Career Matches': 'आपके करियर मैच',
        'Skill Gaps': 'स्किल गैप',
        'Learning Roadmap': 'लर्निंग रोडमैप',
        'Salary Range': 'वेतन सीमा',
        'Growth Rate': 'विकास दर',
        
        # Resume builder
        'Build Your Resume': 'अपना रिज्यूमे बनाएं',
        'Resume Preview': 'रिज्यूमे प्रीव्यू',
        'Download Resume': 'रिज्यूमे डाउनलोड करें',
        'Template': 'टेम्प्लेट',
        
        # Interview prep
        'Interview Questions': 'इंटरव्यू प्रश्न',
        'Practice Questions': 'अभ्यास प्रश्न',
        'Sample Answer': 'नमूना उत्तर',
        'Interview Tips': 'इंटरव्यू टिप्स',
        
        # Settings
        'Activity History': 'गतिविधि इतिहास',
        'User Statistics': 'उपयोगकर्ता आंकड़े',
        'Feedback': 'फीडबैक'
    }
}

def get_text(key, language='en'):
    """Get translated text for a given key and language"""
    if language in TRANSLATIONS and key in TRANSLATIONS[language]:
        return TRANSLATIONS[language][key]
    # Fallback to English if translation not found
    return TRANSLATIONS['en'].get(key, key)

def get_all_translations(language='en'):
    """Get all translations for a specific language"""
    return TRANSLATIONS.get(language, TRANSLATIONS['en'])
