import google.generativeai as genai
from config import GEMINI_API_KEY, MODEL_NAME
from prompt_template import SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

def distill_context(text):
    prompt = f"""
{SYSTEM_PROMPT}

CONTEXT:
{text}
"""
    return model.generate_content(prompt).text
