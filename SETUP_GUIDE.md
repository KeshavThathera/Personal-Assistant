# Setup Guide - AI Communication Firewall

This guide covers setting up both the Android frontend and the FastAPI backend.

## 1. Backend Setup (Intelligence Layer)
The backend requires Python 3.9+.

1. **Install Dependencies:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Configure AI:**
   - Create a `.env` file from `.env.example`.
   - Set `GEMINI_API_KEY` with your key from [Google AI Studio](https://aistudio.google.com/app/apikey).
3. **Run Server:**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0
   ```

## 2. Android Setup (Capture Layer)
The app is built with Kotlin and requires Android Studio.

1. **Open Project:**
   - Open the `android/` folder in Android Studio.
2. **Build Configuration:**
   - Ensure you have the Android SDK for API 33 installed.
   - Sync Gradle files.
3. **Permissions:**
   - Grant **Notification Access** via the button in the app (Settings > Notifications > Device & app notifications).
   - Grant **SMS Permissions** when prompted.
4. **API Integration:**
   - Update `ApiService.kt` (once implemented) with your computer's local IP address if running the backend locally.

## 3. Testing the Flow
1. Run the Backend and ensure it says "API is running".
2. Launch the Android app on a physical device or emulator.
3. Grant Notification Access.
4. Set a WhatsApp message to the device.
5. Watch the Android Logcat for "NotificationCapture" logs.
