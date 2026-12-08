import time
from pydantic import BaseModel
from google import genai
from google.genai import types
from golden_data import resumes

client = genai.Client(api_key="AQ.Ab8RN6LryUFTvKgKBnL9XwMd7yurZ30B20hWcYC1_4cfNnP5bg")

class ResumeSchema(BaseModel):
    name: str
    skills: list[str]
    years_experience: int

def ask_safe(prompt, config):
    for attempt in range(6):
        try:
            res = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=config
            )
            return res.text
        except Exception:
            print("Server 503 busy, waiting 10s to retry...", flush=True)
            time.sleep(10)
    return ""

def test_extraction(use_json_mode: bool):
    invalid_count = 0
    for text in resumes:
        prompt = f"Extract name, skills, and years_experience from: {text}"
        config = types.GenerateContentConfig(temperature=0)
        if use_json_mode:
            config = types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json",
                response_schema=ResumeSchema
            )
        out = ask_safe(prompt, config)
        try:
            ResumeSchema.model_validate_json(out)
        except Exception:
            invalid_count += 1
        time.sleep(2)
    return invalid_count

print(f"Plain Mode Invalid: {test_extraction(False)}/5", flush=True)
print(f"JSON Mode Invalid: {test_extraction(True)}/5", flush=True)