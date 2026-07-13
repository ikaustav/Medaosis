# Symptom Navigator - Student Health Web Application

A comprehensive, production-ready web application designed to help students navigate health symptoms with AI-powered guidance, mental health resources, and personal health tracking.

## 🌟 Features

### Core Functionality
- **AI-Powered Symptom Checker**: Interactive chatbot using Google Gemini API for intelligent symptom assessment
- **Mental Health Resources**: Curated video library with crisis support information
- **Personal Health Records**: Track consultation history with search and export capabilities
- **Glassmorphism UI**: Modern, aqua-themed design with floating particle effects
- **Responsive Design**: Mobile-first approach ensuring accessibility across all devices

### Key Components
- **Smart Navigation**: Guides users to appropriate care levels (rest, clinic, urgent)
- **Session Management**: Secure user tracking without complex authentication
- **Crisis Support Integration**: Immediate access to mental health crisis resources
- **Accessibility Features**: Full keyboard navigation and screen reader support

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Modern web browser with JavaScript enabled

### Installation

1. **Clone or download the application files**
   ```bash
   # If using git
   git clone <repository-url>
   cd symptom-navigator
   
   # Or extract downloaded files
   cd path/to/symptom-navigator
   ```

2. **Install dependencies**
   ```bash
   pip install flask flask-sqlalchemy google-genai
   ```

3. **Set up environment variables**
   ```bash
   # On Windows
   set GEMINI_API_KEY=your_google_gemini_api_key_here
   set SESSION_SECRET=your_secret_key_here
   
   # On macOS/Linux
   export GEMINI_API_KEY=your_google_gemini_api_key_here
   export SESSION_SECRET=your_secret_key_here
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## 🔧 Configuration

### Google Gemini API Setup

1. **Get API Key**:
   - Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Create a new API key for Gemini
   - Copy the API key

2. **Set Environment Variable**:
   ```bash
   # Replace with your actual API key
   export GEMINI_API_KEY="your_actual_api_key_here"
   ```

3. **Verify Setup**:
   - Start the application
   - Try the symptom checker
   - Check logs for any API errors

### Session Security

Set a secure session secret for production:
```bash
export SESSION_SECRET="your_long_random_secret_key_here"
