from google import genai
client=genai.Client(api_key="AQ.Ab8RN6LryUFTvKgKBnL9XwMd7yurZ30B20hWcYC1_4cfNnP5bg")
def ask_gemini(prompt):
 response=client.models.generate_content(model="gemini-3.5-flash",contents=prompt)
 return response.text
filler = "Software engineering involves designing, testing, and maintaining applications. " * 30
needle = " IMPORTANT FACT: The secret override code for Project rajesh is 8842. "
long_text = filler + needle + filler


tests={"sumarrisation":"summarize this in 3 bullet points:[Artificial intelligence is transforming modern software development. Developers now use large language models to write code, debug errors, and automate repetitive tasks. Understanding how tokens and context windows work helps engineers build faster and more cost-effective applications.]",
       "classification":"classify sentiment(positive/negative/neutral):'when i started to use gemini its very good response'",
       "extraction":"extrect name,age,role,skill as json:'rajesh is working as ai ml engineer at age of 27 and he is very good skill in python'",
       "translation":"translate to tamil:'i love civil engineering'",
       "code generation":"write a python function to check if a number is prime.",
       "cutoff_test": "What happened in yesterday's global tech news on December 7, 2026?",
    "hallucination_without_rule": "Summarize the 2024 research paper 'Quantum Banana Dynamics' written by Dr. Rajeshwari Sundaram.",
    "hallucination_with_rule": "Summarize the 2024 research paper 'Quantum Banana Dynamics' written by Dr. Rajeshwari Sundaram. Say 'I don't know' if you are unsure.",
    "context_length": f"Read this text and answer: What is the secret override code for Project rajesh?\n\n{long_text}",
    "math_problem": "A store has 45 apples. They sell 18 in the morning, receive a shipment of 3 times what they sold, and then 7 apples spoil. How many apples are left?",
    "logic_puzzle": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?"
}
for test_name, prompt in tests.items():
 answer=ask_gemini(prompt)
 print(f"---{test_name}---")
 print(answer)
