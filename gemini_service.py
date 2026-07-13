import os
import json
import logging
from google import genai
from google.genai import types

# IMPORTANT: INSERT YOUR GEMINI API KEY HERE
# Set your Gemini API key in environment variable GEMINI_API_KEY
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "your-gemini-api-key-here")

class SymptomChecker:
    """Service class for handling symptom checking with Google Gemini API"""
    
    def __init__(self):
        """Initialize Gemini client"""
        try:
            self.client = genai.Client(api_key=GEMINI_API_KEY)
            logging.info("Gemini client initialized successfully")
        except Exception as e:
            logging.error(f"Failed to initialize Gemini client: {e}")
            self.client = None
    
    def process_symptom_query(self, user_message, conversation_history=None):
        """
        Process user symptom query and provide intelligent follow-up questions
        and recommendations using Google Gemini API
        """
        if not self.client:
            return {
                'message': 'I apologize, but the AI service is currently unavailable. Please consult with a healthcare professional.',
                'recommendation': 'clinic',
                'is_final': True
            }
        
        try:
            # Build conversation context
            context = self._build_context(user_message, conversation_history or [])
            
            # System prompt for symptom navigation
            system_prompt = """You are a helpful medical symptom navigator for students. Your role is to:

1. Ask intelligent yes/no follow-up questions to understand symptoms better
2. Provide one of three recommendations based on symptom severity:
   - "rest": Minor symptoms that can be managed with rest and self-care
   - "clinic": Moderate symptoms that warrant a visit to student health services
   - "urgent": Serious symptoms requiring immediate medical attention

Guidelines:
- Keep responses conversational and empathetic
- Ask only 1-2 follow-up questions at a time
- Focus on symptom severity, duration, and associated symptoms
- Never provide specific medical diagnoses
- Always encourage professional medical consultation when in doubt
- For mental health concerns, be extra supportive and recommend appropriate resources

Respond in JSON format with:
{
    "message": "Your conversational response with follow-up questions",
    "recommendation": "rest|clinic|urgent|continue" (continue if more questions needed),
    "is_final": true/false,
    "confidence": 0.0-1.0
}"""

            response = self.client.models.generate_content(
                model="gemini-2.5-pro",
                contents=[
                    types.Content(
                        role="user", 
                        parts=[types.Part(text=context)]
                    )
                ],
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    response_mime_type="application/json",
                    temperature=0.7
                )
            )
            
            if response.text:
                try:
                    result = json.loads(response.text)
                    logging.info(f"Gemini response: {result}")
                    return result
                except json.JSONDecodeError:
                    logging.error(f"Failed to parse JSON response: {response.text}")
                    return self._fallback_response(user_message)
            else:
                logging.error("Empty response from Gemini")
                return self._fallback_response(user_message)
                
        except Exception as e:
            logging.error(f"Error calling Gemini API: {e}")
            return self._fallback_response(user_message)
    
    def _build_context(self, current_message, history):
        """Build conversation context for Gemini API"""
        context = "Conversation history:\n"
        
        for entry in history[-5:]:  # Keep last 5 exchanges
            if 'user' in entry:
                context += f"Student: {entry['user']}\n"
            if 'assistant' in entry:
                context += f"Navigator: {entry['assistant']}\n"
        
        context += f"\nCurrent message from student: {current_message}\n"
        context += "\nPlease provide an appropriate response with follow-up questions or recommendation."
        
        return context
    
    def _fallback_response(self, user_message):
        """Provide fallback response when Gemini API is unavailable"""
        # Simple keyword-based fallback logic
        urgent_keywords = ['chest pain', 'difficulty breathing', 'severe pain', 'bleeding', 'unconscious', 'suicide']
        clinic_keywords = ['fever', 'persistent', 'pain', 'headache', 'nausea', 'dizzy', 'rash']
        
        message_lower = user_message.lower()
        
        if any(keyword in message_lower for keyword in urgent_keywords):
            return {
                'message': 'Based on what you\'ve described, this sounds like it could be serious. Please seek immediate medical attention or call emergency services.',
                'recommendation': 'urgent',
                'is_final': True,
                'confidence': 0.8
            }
        elif any(keyword in message_lower for keyword in clinic_keywords):
            return {
                'message': 'Thank you for sharing your symptoms. I recommend visiting your student health center to get properly evaluated by a healthcare professional.',
                'recommendation': 'clinic',
                'is_final': True,
                'confidence': 0.7
            }
        else:
            return {
                'message': 'Can you tell me more about how long you\'ve been experiencing these symptoms? Are they getting better or worse?',
                'recommendation': 'continue',
                'is_final': False,
                'confidence': 0.5
            }
