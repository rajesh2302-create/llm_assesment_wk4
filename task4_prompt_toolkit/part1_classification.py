import json, time
from google import genai
from google.genai import types
from golden_data import tickets

client = genai.Client(api_key="AQ.Ab8RN6LryUFTvKgKBnL9XwMd7yurZ30B20hWcYC1_4cfNnP5bg")

def evaluate_prompt(file_path):
    template = open(file_path).read()
    correct = 0
    for item in tickets:
        prompt = template.replace("{ticket}", item["text"])
        res = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0)
        )
        try:
            clean = res.text.strip().removeprefix("```json").removesuffix("```").strip()
            data = json.loads(clean)
            if data.get("category") == item["category"] and data.get("priority") == item["priority"]:
                correct += 1
        except Exception:
            pass
        time.sleep(1.5)
    return correct

for v in ["v1", "v2", "v3"]:
    score = evaluate_prompt(f"prompts/{v}.txt")
    print(f"{v}: {score}/15 ({round(score/15*100)}%)")