# Neel Technologies WhatsApp Bot

A production-ready WhatsApp chatbot for Neel Technologies / Deeptech training institute built with Flask and Twilio API.

## Features

- 🤖 **Intelligent Conversation Flow**: Multi-step conversation to collect user information and course preferences
- 📝 **Data Collection**: Collects name, phone number, and email address
- 🎓 **Course Selection**: 4 available courses with detailed information
- 💾 **Session Management**: Persistent user sessions with multiple storage options
- 🔄 **Restart Functionality**: Users can restart the conversation anytime
- ✅ **Input Validation**: Robust validation for user inputs
- 🛡️ **Security**: Input sanitization and error handling
- 📊 **Admin Endpoints**: Monitor sessions and manage users
- 🚀 **Production Ready**: Logging, error handling, and scalable architecture

## Available Courses

1. **Data Science** - Master data analysis, machine learning, and statistical modeling
2. **Full Stack Development** - Learn frontend and backend development with modern technologies
3. **Cloud Computing** - Master cloud platforms and infrastructure management
4. **Python Programming** - Learn Python from basics to advanced applications

## Conversation Flow

1. **Greeting**: Welcome message and instructions
2. **Information Collection**: Collect name, phone, and email
3. **Course Selection**: Present available courses and get user choice
4. **Completion**: Thank user and provide course details
5. **Follow-up**: Team contacts user within 24 hours

## Setup Instructions

### Prerequisites

- Python 3.7+
- Twilio Account with WhatsApp API access
- ngrok (for local development)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd whatsapp_bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp env_example.txt .env
   ```
   
   Edit `.env` file with your Twilio credentials:
   ```
   SECRET_KEY=your-secret-key
   TWILIO_ACCOUNT_SID=your-twilio-account-sid
   TWILIO_AUTH_TOKEN=your-twilio-auth-token
   TWILIO_PHONE_NUMBER=whatsapp:+1234567890
   SESSION_STORAGE_TYPE=memory
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Expose your local server** (for development)
   ```bash
   ngrok http 5000
   ```

6. **Configure Twilio Webhook**
   - Go to Twilio Console → Messaging → Settings → WhatsApp Sandbox
   - Set the webhook URL to: `https://your-ngrok-url.ngrok.io/whatsapp`

## Configuration Options

### Session Storage

The bot supports multiple session storage options:

- **Memory** (default): Sessions stored in memory (lost on restart)
- **File**: Sessions stored in JSON file (persistent)

Set `SESSION_STORAGE_TYPE=file` in your environment to use file storage.

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `SECRET_KEY` | Flask secret key | Yes |
| `TWILIO_ACCOUNT_SID` | Your Twilio Account SID | Yes |
| `TWILIO_AUTH_TOKEN` | Your Twilio Auth Token | Yes |
| `TWILIO_PHONE_NUMBER` | Your Twilio WhatsApp number | Yes |
| `SESSION_STORAGE_TYPE` | Session storage type (memory/file) | No |
| `DEBUG` | Enable debug mode | No |
| `PORT` | Server port | No |

## API Endpoints

### Webhook Endpoint
- **POST** `/whatsapp` - Main webhook for Twilio WhatsApp messages

### Admin Endpoints
- **GET** `/` - Health check
- **GET** `/admin/sessions` - View all user sessions
- **POST** `/admin/reset/<phone_number>` - Reset specific user session

## Usage Examples

### User Conversation Flow

1. User sends any message → Bot greets and asks for information
2. User provides name, phone, email → Bot asks for course selection
3. User selects course → Bot provides course details and thanks user
4. User types "restart" → Bot resets session and starts over

### Admin Commands

```bash
# View all sessions
curl http://localhost:5000/admin/sessions

# Reset user session
curl -X POST http://localhost:5000/admin/reset/+1234567890
```

## Production Deployment

### Using Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## Project Structure

```
whatsapp_bot/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── session_manager.py     # Session management
├── message_handler.py     # Message processing logic
├── validators.py          # Input validation
├── requirements.txt       # Python dependencies
├── env_example.txt       # Environment variables example
└── README.md             # This file
```

## Error Handling

The bot includes comprehensive error handling:

- Input validation with helpful error messages
- Session management errors
- Twilio API errors
- General exception handling with user-friendly messages

## Logging

The application logs:
- Incoming messages
- Outgoing responses
- Errors and exceptions
- Session management events

## Security Features

- Input sanitization to prevent injection attacks
- Environment variable configuration
- Error message sanitization
- Session isolation by phone number

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support or questions, please contact the development team at Neel Technologies. 