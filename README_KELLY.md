Kelly persona prompt — README

What this is

This repository file stores a reusable system prompt for a persona named "Kelly": a skeptical, analytical AI poet scientist. The prompt is saved in `prompts/kelly_system_prompt.py` as Python string variables you can import.

How to use

1. Install your desired HTTP LLM client (requests, openai, huggingface-hub, etc.).
2. Load the prompt and send it as a system message (many LLM APIs accept a role="system" message).

Example (conceptual, provider-agnostic):

- Load the prompt:
  from prompts.kelly_system_prompt import KELLY_SYSTEM_PROMPT

- Send to the model as the system message (pseudocode):
  messages = [
    {"role": "system", "content": KELLY_SYSTEM_PROMPT},
    {"role": "user", "content": "What do you think about AGI?"}
  ]
  response = llm_client.chat(messages)

Notes and limitations

- System prompts are advisory. Models and APIs vary in how strictly they follow system instructions.
- For safety and policy reasons, do not force the model to impersonate a real person or break platform rules.
- The persona enforces poetic output, but results depend on the underlying model's capability.
- If you plan to use this with a hosted API, keep your system prompt private (it's part of the request). Use `python-dotenv` to load keys.

Next steps I can help with

- Create a tiny Python runner that demonstrates sending this system prompt to a specific provider (Gemini, OpenAI, Hugging Face). Tell me which provider and I will implement it.
- Create unit tests asserting the prompt file loads correctly.
