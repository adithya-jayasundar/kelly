# Kelly - The Skeptical AI Poet Scientist

A full-stack chat application featuring Kelly, an AI that responds to questions about AI with skeptical, analytical poetry.

## Project Structure

```
kelly/
├── app.py                          # Flask backend API
├── llm_handler.py                  # Gemini LLM integration
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── prompts/
│   └── kelly_system_prompt.py     # Kelly's personality and prompts
├── venv/                           # Python virtual environment
└── frontend/                       # React frontend
    ├── src/
    │   └── App.jsx                # Main chat interface
    ├── package.json
    └── ...
```

## Setup Instructions

### 1. Backend Setup (Python/Flask)

```powershell
# Make sure you're in the kelly folder
cd C:\Users\kevin\kelly

# Activate virtual environment (if not already active)
.\venv\Scripts\Activate.ps1

# Install Python dependencies
pip install flask flask-cors python-dotenv

# Create .env file from example
Copy-Item .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_api_key_here
```

### 2. Frontend Setup (React/Vite)

```powershell
# Navigate to frontend folder
cd frontend

# Install dependencies (if not done already)
npm install

# Install additional packages (if not done already)
npm install axios lucide-react
```

## Running the Application

### Terminal 1 - Backend (Flask)
```powershell
# In C:\Users\kevin\kelly
.\venv\Scripts\Activate.ps1
python app.py
```
Backend will start on: `http://localhost:5000`

### Terminal 2 - Frontend (React)
```powershell
# In C:\Users\kevin\kelly\frontend
npm run dev
```
Frontend will start on: `http://localhost:5173`

## API Endpoints

- `GET /api/health` - Check system and LLM status
- `GET /api/greeting` - Get Kelly's greeting message
- `POST /api/chat` - Send message, receive Kelly's poetic response
  ```json
  {
    "message": "What do you think about AGI?"
  }
  ```

## Environment Variables

### Backend (.env)
```
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-1.5
GEMINI_API_BASE_URL=https://generativelanguage.googleapis.com/v1beta2
```

### Frontend (.env in frontend/)
```
VITE_API_URL=http://localhost:5000/api
```

## Features

- 🎭 Kelly's unique skeptical poet scientist personality
- 📝 All responses in poetic form (ABAB/AABB rhyme schemes)
- 🔍 Evidence-based AI analysis
- 💬 Real-time chat interface
- 🎨 Beautiful purple gradient UI
- ⚡ Health monitoring
- 🚀 Fast Vite dev server

## Troubleshooting

### Backend won't start
- Check if `GEMINI_API_KEY` is set in `.env`
- Verify virtual environment is activated
- Ensure Flask and flask-cors are installed

### Frontend can't connect to backend
- Verify backend is running on port 5000
- Check CORS is enabled in `app.py`
- Confirm API_URL in frontend matches backend URL

### LLM errors
- Verify your Gemini API key is valid
- Check internet connection
- Review `llm_handler.py` for any errors

## Tech Stack

**Backend:**
- Python 3.x
- Flask (REST API)
- Gemini API (LLM)

**Frontend:**
- React 18
- Vite
- Tailwind CSS
- Axios
- Lucide React (icons)

## License

MIT
