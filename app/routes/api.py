from flask import Blueprint, request, jsonify, session 
from app import db 
from app.models.user import User
from app.models.deadline import Deadline
from app.models.todo import TodoItem, TodoCategory 
from app.models.pomodoro import PomodoroSession, PomodoroSettings
from app.models.motivation import MotivationalQuote
from app.models.calendar import CalendarEvent

from datetime import datetime, date 
import json

api = Blueprint("api", __name__)

def get_current_user():
    # For now, return a mock user. Replace with actual session mangement 
    return User.query.first() or User(id=1, username="demo_user")