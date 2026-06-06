# AI Communication Firewall

**Intelligent filtering and analysis for mobile communications.**

The **AI Communication Firewall** is a personal assistant designed to solve notification overload. It acts as a smart filter for your digital life by analyzing incoming messages and alerts through a sophisticated AI intelligence layer powered by **Google Gemini**.

---

## 🚀 Overview

The project consists of two main layers:

### 1. Capture Layer (Android)
Built with **Kotlin**, this mobile application monitors system-level notifications and SMS messages. It acts as the gateway, intercepting incoming data and forwarding it to the backend for analysis.
*   **Real-time interception** of WhatsApp, Telegram, and SMS.
*   **Secure handling** using Android's `NotificationListenerService`.

### 2. Intelligence Layer (Backend)
A **FastAPI** server that processes communication data using **Google Gemini 1.5 Flash**.
*   **Hindi-First Support:** Optimized for Hindi, English, and Hinglish.
*   **Urgency Scoring (0-100):** Instantly identifies critical vs. low-priority messages.
*   **Smart Summaries:** Generates concise 3-line summaries of long conversations.
*   **Contextual Replies:** Drafts polite response suggestions based on message intent.

---

## 🛠️ Project Structure

- `/android`: Kotlin source code for the Android application.
- `/backend`: FastAPI source code and AI logic.
- `SETUP_GUIDE.md`: Detailed instructions to get the system running locally.

## ⚙️ Quick Start

1.  **Backend:** Install dependencies in `/backend`, configure your `.env` with a Gemini API Key, and run with `uvicorn`.
2.  **Android:** Open the `/android` project in Android Studio, install on your device, and grant **Notification & SMS permissions**.
3.  **Analysis:** Send a message to your device and watch the backend logs for real-time AI analysis.

---

## 🤝 Contributing
Feel free to fork this project and submit pull requests for any features or bug fixes.

## 📄 License
*Specify your license here (e.g., MIT).*
