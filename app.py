import os
import logging
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix
from gemini_service import SymptomChecker

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configure the database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///symptom_navigator.db"
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Initialize the app with the extension
db.init_app(app)

# Initialize Gemini service
symptom_checker = SymptomChecker()

with app.app_context():
    # Import models to ensure tables are created
    import models
    db.create_all()

@app.route('/')
def index():
    """Landing page with app introduction and call-to-action"""
    return render_template('index.html')

@app.route('/chatbot')
def chatbot():
    """Symptom checker chatbot interface"""
    # Initialize session if needed
    if 'user_id' not in session:
        session['user_id'] = f"user_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    return render_template('chatbot.html')

@app.route('/videos')
def videos():
    """Mental health video guide section"""
    return render_template('videos.html')

@app.route('/records')
def records():
    """Patient records display"""
    if 'user_id' not in session:
        flash('Please start a symptom check session first.', 'info')
        return redirect(url_for('chatbot'))
    
    # Get user's consultation records
    user_records = models.ConsultationRecord.query.filter_by(
        user_id=session['user_id']
    ).order_by(models.ConsultationRecord.timestamp.desc()).all()
    
    return render_template('records.html', records=user_records)

@app.route('/api/chat', methods=['POST'])
def chat_api():
    """Handle chatbot conversations with Gemini API integration"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        conversation_history = data.get('history', [])
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Ensure user session exists
        if 'user_id' not in session:
            session['user_id'] = f"user_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Get AI response using Gemini
        ai_response = symptom_checker.process_symptom_query(
            user_message, 
            conversation_history
        )
        
        # Store the interaction in database
        consultation = models.ConsultationRecord(
            user_id=session['user_id'],
            user_message=user_message,
            ai_response=ai_response['message'],
            recommendation=ai_response.get('recommendation', ''),
            timestamp=datetime.now()
        )
        
        db.session.add(consultation)
        db.session.commit()
        
        return jsonify(ai_response)
        
    except Exception as e:
        logging.error(f"Error in chat API: {str(e)}")
        return jsonify({
            'error': 'Sorry, I encountered an error. Please try again.',
            'message': 'I apologize, but I\'m having trouble processing your request right now. Please try again in a moment.'
        }), 500

@app.route('/api/records/download/<int:record_id>')
def download_record(record_id):
    """Download a specific consultation record"""
    if 'user_id' not in session:
        return jsonify({'error': 'No active session'}), 401
    
    record = models.ConsultationRecord.query.filter_by(
        id=record_id,
        user_id=session['user_id']
    ).first()
    
    if not record:
        return jsonify({'error': 'Record not found'}), 404
    
    record_data = {
        'id': record.id,
        'timestamp': record.timestamp.isoformat(),
        'user_message': record.user_message,
        'ai_response': record.ai_response,
        'recommendation': record.recommendation
    }
    
    return jsonify(record_data)

@app.route('/logout')
def logout():
    """Clear user session"""
    session.clear()
    flash('Session cleared successfully.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
