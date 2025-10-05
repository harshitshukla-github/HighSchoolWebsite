from app import db
from datetime import datetime, timezone

class TodoItem(db.Model):
    __tablename__ = "todo_item"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    completed = db.Column(db.Boolean, default=False)
    priority = db.Column(db.Boolean, default="medium")
    category_id = db.Column(db.Integer, db.ForeignKey('todo_category.id'))
    due_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    completed_at = db.Column(db.DateTime)
    order_index = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            "id": self.id, 
            "title": self.title,
            "description": self.description,
            "completed": self.completed, 
            "priority": self.priority,
            "category": self.category.name if self.category else None, 
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "created_at": self.created_at.isoformat(),
            "order_index": self.order_index
        }
    

class TodoCategory(db.Model):
    __tablename__ = "todo_category"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    color = db.Column(db.String(7), default="#3B82F6")

    todos = db.relationship('TodoItem', backref="category", lazy=True)