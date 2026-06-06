from abc import ABC, abstractmethod
from typing import Dict, Any
import google.generativeai as genai
from .config import settings
import json

class AIProvider(ABC):
    @abstractmethod
    async def analyze_message(self, content: str, context: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def analyze_call(self, notes: str, context: Dict[str, Any]) -> Dict[str, Any]:
        pass

class GeminiProvider(AIProvider):
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    async def _get_analysis(self, prompt: str) -> Dict[str, Any]:
        response = self.model.generate_content(prompt)
        try:
            # Attempt to find JSON in the response
            text = response.text
            start_index = text.find('{')
            end_index = text.rfind('}') + 1
            if start_index != -1 and end_index != -1:
                json_str = text[start_index:end_index]
                return json.loads(json_str)
            else:
                return {
                    "summary": "Error parsing AI response",
                    "importance_score": 0,
                    "category": "Error",
                    "suggested_reply": ""
                }
        except Exception as e:
            print(f"Error in Gemini analysis: {e}")
            return {
                "summary": f"Analysis failed: {str(e)}",
                "importance_score": 0,
                "category": "Error",
                "suggested_reply": ""
            }

    async def analyze_message(self, content: str, context: Dict[str, Any]) -> Dict[str, Any]:
        prompt = f"""
        Analyze the following message from {context.get('sender', 'Unknown')} (App: {context.get('package_name', 'Unknown')}):
        "{content}"
        
        Requirements:
        1. Hindi-first support (if message is in Hindi/Hinglish, understand it well).
        2. Classify urgency/importance (0-100).
        3. Generate a concise summary (max 3 lines).
        4. Category must be one of: Emergency, Family, Business, Spam, Low priority.
        5. Generate a short, polite suggested reply.
        
        Return ONLY valid JSON:
        {{
          "summary": "...",
          "importance_score": 0-100,
          "category": "...",
          "suggested_reply": "..."
        }}
        """
        return await self._get_analysis(prompt)

    async def analyze_call(self, notes: str, context: Dict[str, Any]) -> Dict[str, Any]:
        prompt = f"""
        Analyze the following call details from {context.get('caller_name', 'Unknown')}:
        Notes: "{notes}"
        
        Return ONLY valid JSON:
        {{
          "summary": "Concise summary of call",
          "importance_score": 0-100,
          "category": "Category",
          "suggested_reply": "Recommended follow-up action"
        }}
        """
        return await self._get_analysis(prompt)

def get_ai_provider() -> AIProvider:
    if settings.AI_MODEL_PROVIDER == "gemini":
        return GeminiProvider()
    # Placeholder for Ollama
    raise ValueError(f"Unsupported AI provider: {settings.AI_MODEL_PROVIDER}")
