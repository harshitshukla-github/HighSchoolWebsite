from app import db 
from datetime import datetime, timezone
import random 

class MotivationalQuote(db.Model):
    __tablename__ = "motivational_quote"

    id = db.Column(db.Integer, primary_key=True)
    quote_text = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100))
    # study, success, perseverance, etc.
    category = db.Column(db.String(50))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    @classmethod
    def get_daily_quote(cls, category=None):
        query = cls.query.filter_by(is_active=True)
        if category:
            query = query.filter_by(category=category)

        quotes = query.all()
        return random.choice(quotes) if quotes else None
    
class UserQuoteInteraction(db.Model):
    __tablename__ = "user_quote_interaction"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    quote_id = db.Column(db.Integer, db.ForeignKey('motivational_quote.id'), nullable=False)
    liked = db.Column(db.Boolean, default=False)
    favorited = db.Column(db.Boolean, default=False)
    shared = db.Column(db.Boolean, default=False)
    viewed_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))