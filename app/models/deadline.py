from app import db 
from datetime import datetime, timezone 

class Deadline(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    due_date = db.Column(db.DateTime, nullable=False)
    subject = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default= lambda:datetime.now(timezone.utc))
    completed = db.Column(db.Boolean, default=False)
    priority = db.Column(db.String(20), default="medium")
    status = db.Column(db.String(20), default="pending")
    created_at = db.Column(db.DateTime, default=lambda:datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda:datetime.now(timezone.utc), 
    onupdate=lambda:datetime.now(timezone.utc))
    reminder_sent = db.Column(db.Boolean, default=False)

    @property
    def is_overdue(self):
        return datetime.now(timezone.utc) > self.due_date and self.status == "pending"
    
    @property
    def days_until_due(self):
        return (self.due_date - datetime.now(timezone.utc)).days 
    
    def to_dict(self):
        return {
            "id": self.id, 
            "title": self.title,
            "description": self.description, 
            "due_date": self.due_date.isoformat(), 
            "subject": self.subject, 
            "priority": self.priority, 
            "status": self.status, 
            "is_overdue": self.is_overdue,
            "days_until_due": self.days_until_due
        }