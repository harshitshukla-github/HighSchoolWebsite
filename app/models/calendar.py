from app import db
from datetime import datetime, timezone

class CalendarEvent(db.Model):
    __tablename__ = "calendar_event"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime)
    # deadline, todo, pomodoro, personal
    event_type = db.Column(db.String(50))
    # ID of related deadline/todo item
    related_id = db.Column(db.Integer)
    color = db.Column(db.String(7), default="#3B82F6")
    is_all_day = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title, 
            "description": self.description,
            "start": self.start_date.isoformat(), 
            "end": self.end_date.isoformat() if self.end_date else self.start_date.isoformat(),
            "color": self.color,
            "type": self.event_type
        }