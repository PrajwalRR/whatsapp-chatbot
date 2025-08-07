from typing import Dict, Any, Tuple
from config import Config
from validators import InputValidator

class MessageHandler:
    """Handles message processing and response generation"""
    
    def __init__(self):
        self.validator = InputValidator()
    
    def process_message(self, message: str, session: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """
        Process incoming message and return response with updated session
        Returns: (response_message, updated_session)
        """
        # Sanitize input
        message = self.validator.sanitize_input(message)
        
        # Check for restart command
        if self.validator.is_restart_command(message):
            session['step'] = 'greeting'
            session['user_info'] = {}
            session['course_selected'] = None
            session['completed'] = False
            return self._get_greeting_message(), session
        
        # Handle conversation flow based on current step
        if session['step'] == 'greeting':
            return self._handle_greeting_step(message, session)
        elif session['step'] == 'collecting_info':
            return self._handle_info_collection_step(message, session)
        elif session['step'] == 'selecting_course':
            return self._handle_course_selection_step(message, session)
        elif session['step'] == 'completed':
            return self._handle_completed_step(message, session)
        else:
            # Fallback - reset to greeting
            session['step'] = 'greeting'
            return self._get_greeting_message(), session
    
    def _handle_greeting_step(self, message: str, session: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """Handle the greeting step"""
        session['step'] = 'collecting_info'
        return self._get_info_collection_message(), session
    
    def _handle_info_collection_step(self, message: str, session: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """Handle user information collection"""
        is_valid, user_info, error_message = self.validator.validate_user_info(message)
        
        if not is_valid:
            return error_message, session
        
        session['user_info'] = user_info
        session['step'] = 'selecting_course'
        return self._get_course_selection_message(), session
    
    def _handle_course_selection_step(self, message: str, session: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """Handle course selection"""
        is_valid, course_key, error_message = self.validator.validate_course_selection(message)
        
        if not is_valid:
            return error_message, session
        
        session['course_selected'] = course_key
        session['step'] = 'completed'
        session['completed'] = True
        
        return self._get_completion_message(course_key), session
    
    def _handle_completed_step(self, message: str, session: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """Handle completed conversation"""
        return self._get_already_completed_message(), session
    
    def _get_greeting_message(self) -> str:
        """Generate greeting message"""
        return (
            "🎓 *Welcome to Neel Technologies / Deeptech!*\n\n"
            "Thank you for your interest in our training programs. "
            "I'm here to help you get started with your learning journey.\n\n"
            "Please provide your information in the following format:\n"
            "• *Name* (your full name)\n"
            "• *Phone Number*\n"
            "• *Email Address*\n\n"
            "Please send all three details in separate lines."
        )
    
    def _get_info_collection_message(self) -> str:
        """Generate information collection message"""
        return (
            "📝 *Please provide your details:*\n\n"
            "Please send your information in this exact format:\n\n"
            "*Your Full Name*\n"
            "*Your Phone Number*\n"
            "*Your Email Address*\n\n"
            "Example:\n"
            "John Doe\n"
            "+1234567890\n"
            "john.doe@email.com"
        )
    
    def _get_course_selection_message(self) -> str:
        """Generate course selection message"""
        courses = Config.COURSES
        message = "🎯 *Which course interests you?*\n\n"
        message += "Please select from our available courses:\n\n"
        
        course_options = [
            ("data science", "1"),
            ("full stack development", "2"),
            ("cloud computing", "3"),
            ("python programming", "4")
        ]
        
        for course_key, number in course_options:
            course_info = courses[course_key]
            message += f"*{number}. {course_info['name']}*\n"
            message += f"   Duration: {course_info['duration']}\n"
            message += f"   {course_info['description']}\n\n"
        
        message += "Reply with the number (1-4) or course name to select."
        return message
    
    def _get_completion_message(self, course_key: str) -> str:
        """Generate completion message based on selected course"""
        course_info = Config.COURSES[course_key]
        
        message = f"🎉 *Excellent choice!*\n\n"
        message += f"You've selected *{course_info['name']}*\n\n"
        message += f"*Course Details:*\n"
        message += f"• Duration: {course_info['duration']}\n"
        message += f"• Description: {course_info['description']}\n"
        message += f"• Key Features: {', '.join(course_info['features'])}\n\n"
        message += "✅ *Thank you for your interest!*\n\n"
        message += "Our team will contact you within 24 hours to discuss:\n"
        message += "• Course details and curriculum\n"
        message += "• Schedule and batch timings\n"
        message += "• Pricing and payment options\n"
        message += "• Any questions you may have\n\n"
        message += "If you need to start over, just type *restart*"
        
        return message
    
    def _get_already_completed_message(self) -> str:
        """Generate message for already completed users"""
        return (
            "📞 *You've already submitted your interest!*\n\n"
            "Our team will reach out to you soon with course details and next steps.\n\n"
            "If you'd like to start over or have any questions, type *restart*"
        ) 