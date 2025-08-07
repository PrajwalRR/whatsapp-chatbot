import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for the WhatsApp bot"""
    
    # Flask settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # Twilio settings
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    # Session storage settings
    SESSION_STORAGE_TYPE = os.getenv('SESSION_STORAGE_TYPE', 'memory')  # memory, file, database
    
    # Course information
    COURSES = {
        'data science': {
            'name': 'Data Science',
            'description': 'Master data analysis, machine learning, and statistical modeling',
            'duration': '6 months',
            'features': ['Python', 'Machine Learning', 'Statistics', 'Data Visualization']
        },
        'full stack development': {
            'name': 'Full Stack Development',
            'description': 'Learn frontend and backend development with modern technologies',
            'duration': '8 months',
            'features': ['React', 'Node.js', 'MongoDB', 'Express.js']
        },
        'cloud computing': {
            'name': 'Cloud Computing',
            'description': 'Master cloud platforms and infrastructure management',
            'duration': '4 months',
            'features': ['AWS', 'Azure', 'Docker', 'Kubernetes']
        },
        'python programming': {
            'name': 'Python Programming',
            'description': 'Learn Python from basics to advanced applications',
            'duration': '3 months',
            'features': ['Python Basics', 'OOP', 'Web Development', 'Automation']
        }
    } 