# Symptom Navigator - Student Health Web Application

## Overview

Symptom Navigator is a comprehensive student health web application that combines AI-powered symptom assessment with mental health resources and personal health tracking. The application guides students through symptom evaluation using conversational AI to determine appropriate care levels (rest, clinic visit, or urgent care), while providing curated mental health video resources and maintaining consultation history records.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Modern Glass UI Design**: Implements glassmorphism aesthetic with aqua/teal color scheme, floating particles animation, and responsive mobile-first design
- **Progressive Web App Features**: Single-page application structure with dynamic content loading and interactive chat interface
- **Accessibility-First Approach**: Full keyboard navigation support, screen reader compatibility, and semantic HTML structure
- **Component-Based JavaScript**: Modular architecture with separate classes for ChatBot, ParticleSystem, and VideoManager functionality

### Backend Architecture
- **Flask Web Framework**: Lightweight Python web server with session-based user tracking
- **RESTful API Design**: JSON-based endpoints for chatbot interactions, record management, and data retrieval
- **SQLAlchemy ORM**: Database abstraction layer with model-based data management for consultation records
- **Session Management**: Secure user tracking without complex authentication using Flask sessions

### Data Storage Solution
- **SQLite Database**: Lightweight embedded database for storing consultation records with full-text search capabilities
- **Consultation Record Model**: Tracks user interactions including messages, AI responses, recommendations, and timestamps
- **Export Functionality**: JSON and CSV export capabilities for user data portability

### AI Integration Architecture
- **Google Gemini API Service**: Dedicated service class (SymptomChecker) for AI-powered symptom assessment
- **Conversation Context Management**: Maintains chat history for contextual follow-up questions
- **Intelligent Routing Logic**: Three-tier recommendation system (rest/clinic/urgent) based on symptom severity analysis
- **Fallback Handling**: Graceful degradation when AI service is unavailable

## External Dependencies

### Third-Party APIs
- **Google Gemini API**: Primary AI service for symptom assessment and conversational interface (requires API key configuration)

### Python Dependencies
- **Flask**: Web framework for HTTP handling and routing
- **Flask-SQLAlchemy**: Database ORM and management
- **google-genai**: Official Google Gemini API client library

### Frontend Libraries
- **Feather Icons**: Lightweight icon system for UI elements
- **Google Fonts (Inter)**: Typography for modern, accessible text rendering

### Media Resources
- **Pixabay Images**: Stock photography for visual content (mental health resources, hero images)
- **YouTube/Vimeo Integration**: Embedded video player support for mental health resource library

### Infrastructure
- **SQLite**: File-based database system (production deployment may require PostgreSQL upgrade)
- **Environment Variables**: Configuration management for API keys and session secrets
- **Static Asset Serving**: Flask static file handling for CSS, JavaScript, and media assets