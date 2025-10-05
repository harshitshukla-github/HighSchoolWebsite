from app import db 
from datetime import datetime, timezone

class PomodoroSession(db.Model):
    __tablename__ = "pomodoro_session"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    task_name = db.Column(db.String(200))
    duration = db.Column(db.Integer, default=25) # Minutes 
    break_duration = db.Column(db.Integer, default=5) # Minutes 
    completed = db.Column(db.Boolean, default=False)
    started_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    completed_at = db.Column(db.DateTime)
    # sesstion_type = work, short_break, long_break
    session_type = db.Column(db.String(20), default="work") 

    def to_dict(self):
        return {
            "id": self.id, 
            "task_name": self.task_name, 
            "duration": self.duration, 
            "completed": self.completed,
            "started_at": self.started_at.isoformat(), 
            "session_type": self.session_type
        }
    
class PomodoroSettings(db.Model):
    __tablename__ = "pomodoro_settings" 

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False, unique=True)
    work_duration = db.Column(db.Integer, default=25)
    short_break = db.Column(db.Integer, default=5)
    long_break = db.Column(db.Integer, default=30)
    sessions_before_long_break = db.Column(db.Integer, default=4)

    user = db.relationship("User", backref=db.backref("pomodoro_settings",
    uselist=False))
