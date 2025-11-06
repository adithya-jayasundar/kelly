"""Gemini-only LLM handler

Simple, dependency-free handler that uses the Python standard library to
call Google Generative Language (Gemini) REST endpoints.

This file intentionally avoids third-party imports (requests, python-dotenv)
so linters won't flag unresolved imports. If you prefer requests/dotenv,
install them and I can update the code.
"""

import os
import json
import ssl
import urllib.request
import urllib.parse
from typing import Optional


def _load_dotenv_simple(path: str = '.env') -> None:
    """Load a simple .env file into os.environ (no dependency on python-dotenv).

    Lines supported: KEY=VALUE (quotes optional). Ignores blank lines and lines
    starting with '#'. Does not override existing environment variables.
    """
    try:
        if not os.path.exists(path):
            return
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    continue
                key, val = line.split('=', 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = val
    except Exception:
        # Tolerate any file read/parse errors and continue
        return


# Load .env (if present) into environment for convenience
_load_dotenv_simple()


class LLMHandler:
    """Gemini-only LLM handler using standard library HTTP.

    Example:
        handler = LLMHandler()
        out = handler.generate_response(system_prompt, "Tell me a haiku.")
    """

    def __init__(self) -> None:
        self.model = None
        self.base_url = None
        self.api_key = None
        self.use_bearer = False
        self._init_gemini()

    def _init_gemini(self) -> None:
        """Initialize Gemini-related settings from environment variables."""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError('GEMINI_API_KEY not found in environment or .env file')
        self.api_key = api_key
        self.model = os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')
        self.base_url = os.getenv('GEMINI_API_BASE_URL', 'https://generativelanguage.googleapis.com/v1beta')
        self.use_bearer = os.getenv('GEMINI_USE_BEARER', 'false').lower() in ('1', 'true', 'yes')

    def generate_response(self, system_prompt: str, user_message: str, temperature: float = 0.7) -> str:
        """Generate text from Gemini. Returns best-effort extracted text.

        Raises HTTP/JSON exceptions on network or parse errors.
        """
        return self._generate_gemini(system_prompt, user_message, temperature)

    def _generate_gemini(self, system_prompt: str, user_message: str, temperature: float) -> str:
        url = f"{self.base_url}/models/{self.model}:generateContent"
        params = {'key': self.api_key}
        headers = {'Content-Type': 'application/json'}

        if self.use_bearer:
            headers['Authorization'] = f"Bearer {self.api_key}"
            params = {}

        if params:
            url = url + '?' + urllib.parse.urlencode(params)

        # Gemini API format: combine system prompt and user message
        combined_prompt = f"{system_prompt}\n\nUser: {user_message}\n\nKelly:"
        
        payload = {
            'contents': [{
                'parts': [{
                    'text': combined_prompt
                }]
            }],
            'generationConfig': {
                'temperature': float(temperature),
                'maxOutputTokens': 2048,
            }
        }

        data = json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers=headers, method='POST')
        ctx = ssl.create_default_context()

        try:
            with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
                raw = resp.read().decode('utf-8')
                parsed = json.loads(raw)
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            print(f"🔍 Full error response: {error_body}")
            print(f"🔍 Requested URL: {url}")
            print(f"🔍 Model: {self.model}")
            raise Exception(f"Gemini API Error {e.code}: {error_body}")

        # Parse Gemini response format
        # Expected: {'candidates': [{'content': {'parts': [{'text': '...'}]}}]}
        try:
            candidates = parsed.get('candidates', [])
            if candidates and len(candidates) > 0:
                candidate = candidates[0]
                
                # Check finish reason
                finish_reason = candidate.get('finishReason', '')
                if finish_reason == 'MAX_TOKENS':
                    print("⚠️ Warning: Response was truncated due to MAX_TOKENS limit")
                
                content = candidate.get('content', {})
                parts = content.get('parts', [])
                if parts and len(parts) > 0:
                    text = parts[0].get('text', '')
                    if text:
                        return text
                
                # If no text in parts, return finish reason info
                if finish_reason:
                    return f"(Response generation ended with: {finish_reason}. No text content returned.)"
        except Exception as e:
            print(f"⚠️ Error parsing response: {e}")
            pass

        # Fallback: return the raw JSON string
        return json.dumps(parsed)

    def health_check(self) -> dict:
        """Basic health check: GET model info from the API if available."""
        try:
            url = f"{self.base_url}/models/{self.model}"
            params = {'key': self.api_key}
            headers = {}
            
            if self.use_bearer:
                headers['Authorization'] = f"Bearer {self.api_key}"
                params = {}
                
            if params:
                url = url + '?' + urllib.parse.urlencode(params)

            req = urllib.request.Request(url, headers=headers, method='GET')
            ctx = ssl.create_default_context()
            with urllib.request.urlopen(req, context=ctx, timeout=6) as resp:
                raw = resp.read().decode('utf-8')
                parsed = json.loads(raw)
            return {'status': 'healthy', 'provider': 'gemini', 'model': self.model, 'model_info': parsed}
        except Exception as e:
            return {'status': 'unhealthy', 'provider': 'gemini', 'error': str(e)}
