#!/usr/bin/env python3
"""
Test script for the WhatsApp bot
Simulates conversation flow for testing purposes
"""

import json
from session_manager import session_manager
from message_handler import MessageHandler

def test_conversation_flow():
    """Test the complete conversation flow"""
    
    # Initialize message handler
    handler = MessageHandler()
    
    # Test phone number
    test_phone = "+1234567890"
    
    print("🤖 Testing Neel Technologies WhatsApp Bot")
    print("=" * 50)
    
    # Test 1: Initial greeting
    print("\n📱 Test 1: Initial greeting")
    print("User: Hi")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("Hi", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 2: Valid user info
    print("\n📱 Test 2: Valid user information")
    print("User: John Doe\n+1234567890\njohn.doe@email.com")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("John Doe\n+1234567890\njohn.doe@email.com", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 3: Course selection
    print("\n📱 Test 3: Course selection")
    print("User: 1")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("1", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 4: Already completed
    print("\n📱 Test 4: Already completed")
    print("User: Hello again")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("Hello again", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 5: Restart functionality
    print("\n📱 Test 5: Restart functionality")
    print("User: restart")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("restart", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 6: Invalid user info
    print("\n📱 Test 6: Invalid user information")
    print("User: John")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("John", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    # Test 7: Invalid course selection
    print("\n📱 Test 7: Invalid course selection")
    print("User: 5")
    session = session_manager.get_session(test_phone)
    response, updated_session = handler.process_message("5", session)
    print(f"Bot: {response}")
    session_manager.update_session(test_phone, updated_session)
    
    print("\n" + "=" * 50)
    print("✅ All tests completed!")
    
    # Show final session state
    final_session = session_manager.get_session(test_phone)
    print(f"\n📊 Final session state:")
    print(json.dumps(final_session, indent=2))

def test_course_selection():
    """Test different course selection methods"""
    
    handler = MessageHandler()
    test_phone = "+9876543210"
    
    print("\n🎓 Testing Course Selection Methods")
    print("=" * 40)
    
    # Start fresh session
    session = session_manager.get_session(test_phone)
    session['step'] = 'selecting_course'
    session_manager.update_session(test_phone, session)
    
    # Test different course inputs
    test_inputs = [
        "1",
        "data science",
        "2", 
        "full stack development",
        "3",
        "cloud computing",
        "4",
        "python programming",
        "invalid"
    ]
    
    for i, test_input in enumerate(test_inputs, 1):
        print(f"\n📱 Test {i}: Course selection")
        print(f"User: {test_input}")
        session = session_manager.get_session(test_phone)
        response, updated_session = handler.process_message(test_input, session)
        print(f"Bot: {response[:100]}...")
        session_manager.update_session(test_phone, updated_session)

if __name__ == "__main__":
    test_conversation_flow()
    test_course_selection() 