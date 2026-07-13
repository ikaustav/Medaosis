from app import db
from datetime import datetime

class ConsultationRecord(db.Model):
    """Model for storing user consultation records"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), nullable=False)
    user_message = db.Column(db.Text, nullable=False)
    ai_response = db.Column(db.Text, nullable=False)
    recommendation = db.Column(db.String(50), default='')  # rest, clinic, urgent
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ConsultationRecord {self.id}: {self.user_id} at {self.timestamp}>'
    
    def to_dict(self):
        """Convert record to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user_message': self.user_message,
            'ai_response': self.ai_response,
            'recommendation': self.recommendation,
            'timestamp': self.timestamp.isoformat()
        }
