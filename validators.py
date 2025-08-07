import re
from typing import Dict, Tuple, Optional

class InputValidator:
    """Validates user input for the WhatsApp bot"""
    
    @staticmethod
    def validate_user_info(user_input: str) -> Tuple[bool, Dict[str, str], str]:
        """
        Validate user information input (name, phone, email)
        Returns: (is_valid, parsed_info, error_message)
        """
        lines = [line.strip() for line in user_input.split('\n') if line.strip()]
        
        if len(lines) < 3:
            return False, {}, "Please provide your name, phone number, and email address on separate lines."
        
        name = lines[0]
        phone = lines[1]
        email = lines[2]
        
        # Validate name
        if not name or len(name) < 2:
            return False, {}, "Please provide a valid name (at least 2 characters)."
        
        # Validate phone number (basic validation)
        phone_clean = re.sub(r'[^\d+]', '', phone)
        if len(phone_clean) < 10:
            return False, {}, "Please provide a valid phone number."
        
        # Validate email
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            return False, {}, "Please provide a valid email address."
        
        parsed_info = {
            'name': name,
            'phone': phone_clean,
            'email': email.lower()
        }
        
        return True, parsed_info, ""
    
    @staticmethod
    def validate_course_selection(course_input: str) -> Tuple[bool, str, str]:
        """
        Validate course selection
        Returns: (is_valid, course_key, error_message)
        """
        course_input_lower = course_input.lower().strip()
        
        # Map course options to course keys
        course_mapping = {
            '1': 'data science',
            '2': 'full stack development', 
            '3': 'cloud computing',
            '4': 'python programming',
            'data science': 'data science',
            'full stack': 'full stack development',
            'full stack development': 'full stack development',
            'cloud': 'cloud computing',
            'cloud computing': 'cloud computing',
            'python': 'python programming',
            'python programming': 'python programming'
        }
        
        if course_input_lower in course_mapping:
            return True, course_mapping[course_input_lower], ""
        else:
            return False, "", "Please select a valid course option (1-4 or course name)."
    
    @staticmethod
    def is_restart_command(message: str) -> bool:
        """Check if the message is a restart command"""
        return message.lower().strip() in ['restart', 'start over', 'begin again', 'reset']
    
    @staticmethod
    def sanitize_input(input_text: str) -> str:
        """Sanitize user input to prevent injection attacks"""
        # Remove potentially dangerous characters
        sanitized = re.sub(r'[<>"\']', '', input_text)
        return sanitized.strip() 