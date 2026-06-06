# Backend - AI Communication Firewall

FastAPI-powered AI analysis layer for message and call intelligence.

## Setup Instructions

1. **Python Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   - Copy `.env.example` to `.env`.
   - Add your [Gemini API Key](https://aistudio.google.com/app/apikey).

3. **Run the Server:**
   ```bash
   uvicorn backend.main:app --reload
   ```

4. **API Endpoints:**
   - `GET /`: Health check.
   - `POST /analyze_message`: Analyze WhatsApp/SMS/App notifications.
   - `POST /analyze_call`: Analyze call notes/logs.

## AI Logic
- **Hindi-First:** Optimized for Hindi, English, and Hinglish.
- **Urgency Scoring:** Returns 0-100 based on context.
- **Summarization:** Concise 3-line Max summaries.
