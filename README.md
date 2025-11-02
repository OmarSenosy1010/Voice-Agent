# Voice Automation Agent

A voice-based scheduling assistant that can list available appointment slots and book appointments via voice commands in English. The agent communicates with a RESTful API to manage schedule data.

## 🎯 Project Overview

This project implements a **Voice Automation Agent** that:
- Answers questions about schedules and appointments
- Helps book appointments in English via voice commands
- Integrates with a RESTful API for schedule management

Perfect for use cases like hospitals, clinics, offices, or any business that needs voice-based appointment scheduling.

## ✨ Features

- **Voice Recognition**: Uses Google Speech Recognition for accurate voice input
- **Text-to-Speech**: Converts responses to natural speech using gTTS
- **Schedule Management**: Lists available appointment slots via API
- **Voice Booking**: Books appointments through natural voice commands
- **Flexible Time Parsing**: Accepts time in various formats (e.g., "10:00 AM", "eleven AM")

## 📋 Requirements

- Python 3.7+
- Microphone access
- Internet connection (for Google Speech Recognition and gTTS)

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd voice_agent
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install PyAudio:**
   - **Windows**: Download a prebuilt wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) or install via:
     ```bash
     pip install pipwin
     pipwin install pyaudio
     ```
   - **macOS**: 
     ```bash
     brew install portaudio
     pip install pyaudio
     ```
   - **Linux**: 
     ```bash
     sudo apt-get install portaudio19-dev python3-pyaudio
     pip install pyaudio
     ```

## 📖 Usage

### Step 1: Start the API Server

Open a terminal and run:
```bash
python app.py
```

The Flask API will start on `http://127.0.0.1:5000` with the following endpoints:
- `GET /schedules` - Returns all available appointment slots
- `POST /book` - Books a slot by ID

### Step 2: Run the Voice Agent

Open another terminal and run:
```bash
python voice_agent.py
```

The agent will greet you and wait for voice commands.

### Voice Commands

- **List schedules**: Say "list", "available", or "schedule"
- **Book a slot**: Say "book" and then specify the time (e.g., "11:00 AM" or "eleven AM")
- **Exit**: Say "exit", "stop", or "quit"

### Example Interaction

```
Agent: "Hello, I am your scheduling assistant."
Agent: "How can I help you? Say: list, or book a slot, or exit."
You: "list"
Agent: "Available slots are: 10:00 AM, 11:00 AM"

Agent: "How can I help you?"
You: "book"
Agent: "Please say the time you want to book, for example eleven AM or 10:00 AM"
You: "eleven AM"
Agent: "Your appointment at 11:00 AM is booked."
```

## 📁 Project Structure

```
voice_agent/
├── app.py                 # Flask API server for schedule management
├── voice_agent.py         # Voice assistant client
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🔧 API Endpoints

### GET /schedules
Returns all appointment slots with their availability status.

**Response:**
```json
[
  {"id": 1, "slot": "10:00 AM", "status": "available"},
  {"id": 2, "slot": "11:00 AM", "status": "available"},
  {"id": 3, "slot": "12:00 PM", "status": "booked"},
  {"id": 4, "slot": "01:00 PM", "status": "available"},
  {"id": 5, "slot": "02:00 PM", "status": "available"}
]
```

### POST /book
Books an appointment slot by ID.

**Request Body:**
```json
{
  "id": 2
}
```

**Success Response (200):**
```json
{
  "message": "Booking confirmed!",
  "slot": "11:00 AM"
}
```

**Error Responses:**
- `400`: Missing ID or slot not available
- `404`: Slot not found

## 🛠️ Technical Details

- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: Google Text-to-Speech (gTTS)
- **Audio Playback**: pydub for cross-platform audio playback
- **API Framework**: Flask (RESTful API)
- **HTTP Client**: requests library

## 📝 Notes

- The schedule data is stored in-memory and will reset when the API server restarts
- Make sure your microphone is enabled and working before running the voice agent
- For best results, use the agent in a quiet environment
- Internet connection is required for speech recognition and text-to-speech services

## 🔮 Future Enhancements

- Integration with Google Calendar or Microsoft Graph API
- Persistent database storage (SQLite/PostgreSQL)
- User authentication and multi-user support
- Support for multiple languages
- Email confirmations for bookings
- Better intent parsing using NLP libraries (spaCy, Rasa)

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

Created as part of a technical assessment for Voice Automation Agent project.

---

**Note**: This project uses dummy data for demonstration purposes. For production use, integrate with a real calendar system or database.

