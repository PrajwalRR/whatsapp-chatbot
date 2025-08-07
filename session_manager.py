import json
import os
from datetime import datetime
from typing import Dict, Any
from config import Config

class SessionManager:
    """Manages user sessions with multiple storage options"""
    
    def __init__(self, storage_type='memory'):
        self.storage_type = storage_type
        self.memory_sessions = {}
        self.file_path = 'user_sessions.json'
        
    def get_session(self, phone_number: str) -> Dict[str, Any]:
        """Get user session by phone number"""
        if self.storage_type == 'memory':
            return self.memory_sessions.get(phone_number, self._create_new_session())
        elif self.storage_type == 'file':
            return self._load_from_file(phone_number)
        else:
            raise ValueError(f"Unsupported storage type: {self.storage_type}")
    
    def update_session(self, phone_number: str, session_data: Dict[str, Any]) -> None:
        """Update user session"""
        if self.storage_type == 'memory':
            self.memory_sessions[phone_number] = session_data
        elif self.storage_type == 'file':
            self._save_to_file(phone_number, session_data)
        else:
            raise ValueError(f"Unsupported storage type: {self.storage_type}")
    
    def reset_session(self, phone_number: str) -> None:
        """Reset user session to start over"""
        new_session = self._create_new_session()
        self.update_session(phone_number, new_session)
    
    def _create_new_session(self) -> Dict[str, Any]:
        """Create a new session with default values"""
        return {
            'step': 'greeting',
            'user_info': {},
            'course_selected': None,
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'last_updated': datetime.now().isoformat()
        }
    
    def _load_from_file(self, phone_number: str) -> Dict[str, Any]:
        """Load session from file"""
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r') as f:
                    sessions = json.load(f)
                    return sessions.get(phone_number, self._create_new_session())
        except (json.JSONDecodeError, FileNotFoundError):
            pass
        return self._create_new_session()
    
    def _save_to_file(self, phone_number: str, session_data: Dict[str, Any]) -> None:
        """Save session to file"""
        try:
            sessions = {}
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r') as f:
                    sessions = json.load(f)
            
            session_data['last_updated'] = datetime.now().isoformat()
            sessions[phone_number] = session_data
            
            with open(self.file_path, 'w') as f:
                json.dump(sessions, f, indent=2)
        except Exception as e:
            print(f"Error saving session: {e}")
    
    def get_all_sessions(self) -> Dict[str, Any]:
        """Get all sessions (for admin purposes)"""
        if self.storage_type == 'memory':
            return self.memory_sessions
        elif self.storage_type == 'file':
            try:
                if os.path.exists(self.file_path):
                    with open(self.file_path, 'r') as f:
                        return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                pass
        return {}

# Global session manager instance
session_manager = SessionManager(Config.SESSION_STORAGE_TYPE) 