# AI Career Companion

## Overview

AI Career Companion is a comprehensive career guidance platform built with Streamlit that helps users discover career paths, build resumes, and prepare for interviews. The application provides personalized career suggestions based on user profiles, generates professional resumes, and offers targeted interview preparation materials. The system is designed with a modular architecture to support future AI/LLM integrations while currently using intelligent mock data generation.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit with multi-page application structure
- **UI Design**: Custom CSS styling with gradient themes and card-based layouts
- **Navigation**: Sidebar-based navigation with session state management
- **Internationalization**: Built-in translation system supporting English and Hindi
- **State Management**: Streamlit session state for user data persistence across pages

### Backend Architecture
- **Data Layer**: SQLite database with structured tables for user profiles, career suggestions, resume history, and interview sessions
- **Business Logic**: Modular utility classes handling specific domains:
  - `CareerAdvisor`: Generates career suggestions with skill gap analysis
  - `ResumeBuilder`: Creates professional DOCX documents from user profiles
  - `InterviewPrep`: Provides role-specific interview questions and answers
- **Database Schema**: Normalized tables with foreign key relationships for data integrity
- **Translation System**: Dictionary-based localization with extensible language support

### Data Storage
- **Primary Database**: SQLite with tables for user_profiles, career_suggestions, resume_history, and interview_sessions
- **Session Storage**: Streamlit session state for temporary data and user preferences
- **Document Generation**: In-memory document creation for resume exports

### Authentication & Authorization
- **User Management**: Simple user ID-based system stored in session state
- **Session Handling**: Streamlit's built-in session management
- **Data Access**: User-scoped data access patterns throughout the application

### Key Design Patterns
- **Page-based Architecture**: Separate modules for each major feature (profile, career suggestions, resume builder, interview prep, settings)
- **Utility Layer**: Shared services for database operations, translations, and business logic
- **Template System**: Configurable resume templates with professional layouts
- **Mock Intelligence**: Structured data generation designed for easy AI/LLM integration replacement

## External Dependencies

### Core Framework Dependencies
- **Streamlit**: Web application framework and UI components
- **SQLite3**: Embedded database for data persistence
- **python-docx**: Document generation for resume exports
- **Plotly**: Interactive charts and data visualization

### UI and Visualization
- **Custom CSS**: Gradient styling and responsive card layouts
- **Plotly Express/Graph Objects**: Charts for career analytics and user statistics
- **Streamlit Components**: Native UI elements (forms, buttons, metrics, charts)

### Document Processing
- **python-docx**: Resume document creation with professional formatting
- **BytesIO**: In-memory file handling for document downloads

### Future Integration Points
- **AI/LLM Services**: Architecture designed for OpenAI, Anthropic, or other language model APIs
- **External Career APIs**: Ready for integration with job market data providers
- **Cloud Storage**: Structured for migration to cloud databases (PostgreSQL, MongoDB)
- **Authentication Services**: Extensible for OAuth providers (Google, LinkedIn, GitHub)