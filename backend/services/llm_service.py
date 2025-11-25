from abc import ABC, abstractmethod
import os
import google.generativeai as genai
from typing import Dict, Any
import json

class LLMProvider(ABC):
    """Abstract Base Class for LLM Providers."""
    
    @abstractmethod
    def generate_content(self, prompt: str) -> str:
        pass
    
    @abstractmethod
    def generate_json(self, prompt: str) -> Dict[str, Any]:
        pass

class GeminiProvider(LLMProvider):
    """Concrete implementation using Google Gemini API."""
    
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Warning: GEMINI_API_KEY not found in environment variables.")
        else:
            print(f"DEBUG: API Key found: {api_key[:5]}...{api_key[-5:]}")
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-flash-latest')

    def generate_content(self, prompt: str) -> str:
        try:
            print("DEBUG: Sending request to Gemini...")
            response = self.model.generate_content(prompt)
            print("DEBUG: Response received.")
            return response.text
        except Exception as e:
            print(f"Gemini Error: {e}")
            return "Error generating content."

    def generate_json(self, prompt: str) -> Dict[str, Any]:
        """
        Forces JSON output by appending instructions and parsing the result.
        """
        json_prompt = f"{prompt}\n\nOutput strictly in valid JSON format."
        try:
            response = self.model.generate_content(json_prompt)
            text = response.text
            # Basic cleanup to ensure it's just JSON
            text = text.replace("```json", "").replace("```", "").strip()
            return json.loads(text)
        except Exception as e:
            print(f"Gemini JSON Error: {e}")
            return {}

class MockLLMProvider(LLMProvider):
    """Mock provider for testing without API key."""
    
    def generate_content(self, prompt: str) -> str:
        return "Mock AI Response: This looks like a standard NDA."

    def generate_json(self, prompt: str) -> Dict[str, Any]:
        return {
            "risk_score": 50,
            "clauses": [{"type": "Confidentiality", "text": "Sample text"}],
            "summary": "Mock summary"
        }
