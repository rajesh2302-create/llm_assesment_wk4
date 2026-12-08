import time
from google import genai
from google.genai import types
from golden_data import word_problems

client = genai.Client(api_key="AQ.Ab8RN6LryUFTvKgKBnL9XwMd7yurZ30B20hWcYC1_4cfNnP5bg")

# 1. Chain-of-Thought Test (5 Word Problems)
print("--- Chain-of-Thought Test ---")
for i, prob in enumerate(word_problems[2:], 3):
    res_no_cot = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prob)
    res_cot = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prob + " Think step by step.")
    print(f"Q{i} No-CoT: {res_no_cot.text.splitlines()[-1]}")
    print(f"Q{i} CoT   : {res_cot.text.splitlines()[-1]}\n")
    time.sleep(2)

# 2. Temperature (0, 0.7, 1.2) & Top-P (0.3 vs 0.95)
creative_prompt = "Write a 1-sentence sci-fi story about a robot finding a flower."
for temp in [0.0, 0.7, 1.2]:
    print(f"\n--- Temperature {temp} (5 runs) ---")
    for r in range(3):
        out = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=creative_prompt,
            config=types.GenerateContentConfig(temperature=temp)
        )
        print(f"Run {r+1}: {out.text.strip()}")
        time.sleep(1)

for p in [0.3, 0.95]:
    out = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=creative_prompt,
        config=types.GenerateContentConfig(temperature=1.0, top_p=p)
    )
    print(f"\nTop-P {p}: {out.text.strip()}")