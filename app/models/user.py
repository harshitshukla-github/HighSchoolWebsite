from app import db 
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.now(datetime.timezone.utc))
    last_login = db.Column(db.DateTime)
    timezone = db.Column(db.String(50), default="UTC")

    # Productuvity settings
    daily_goal_pomodoros = db.Column(db.Integer, default=8)
    preferred_quote_category = db.Column(db.String(50), default="study")

    # Relationships 
    deadlines = db.relationship("Deadline", backref="user",
    lazy=True, cascade="all, delete-orphan")
    todos = db.relationship("TodoItem", backref="user", 
    lazy=True, cascade="all, delete-orphan")
    pomodoro_sessions = db.relationship("PomodoroSession", backref="user", 
    lazy=True, cascade="all, delete-orphan")
    calendar_events = db.relationship("CalendarEvent", backref="user", 
    lazy=True, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
    
    def __repr__(self):
        return f"<User>{self.username}"