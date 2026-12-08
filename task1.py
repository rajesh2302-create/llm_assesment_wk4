import tiktoken
import json
encoding=tiktoken.get_encoding("cl100k_base")
sample_data={"name":"rajesh","role":"software developer","skill":"python"}
five_text={"sentence":"rajesh working in a yohotechologies as a ai ml engineer",
           "paragraph":"Artificial intelligence is transforming modern software development. Developers now use large language models to write code, debug errors, and automate repetitive tasks. Understanding how tokens and context windows work helps engineers build faster and more cost-effective applications.",
           "page":"Artificial intelligence is transforming modern software development. Developers now use large language models to write code, debug errors, and automate repetitive tasks. Understanding how tokens and context windows work helps engineers build faster and more cost-effective applications....." * 10,
            "json":json.dumps(sample_data),
            "tamil":"வணக்கம், நான் இப்போது AI படித்துக் கொண்டிருக்கிறேன்.",}
print(f"{'Text Type':<12} | {'Tokens':<8} | {'Words':<8} | {'Words/Token':<12} | {'Fits 8K':<8} | {'Fits 128K':<10}")
print("-" * 70)

for label,text in five_text.items():
    token=len(encoding.encode(text))
    words=len(text.split())
    words_per_token=round(words/token,2)
    fits_8k= token <= 8192
    fits_128k= token <= 131072
    print(f"{label:<12} | {token:<8} | {words:<8} | {words_per_token:<12} | {fits_8k:<8} | {fits_128k:<10}")
def estimate_cost(input_tokens,output_tokens,price_in,price_out):
     input_cost = (input_tokens / 1_000_000) * price_in
     output_cost = (output_tokens / 1_000_000) * price_out
     return input_cost+output_cost

monthly_chats=1000*30
total_in=monthly_chats*1500
total_out=monthly_chats*400
price_in=0.15
price_out=0.60
monthly_cost=estimate_cost(total_in,total_out,0.15,0.60)
print(f"monthly_cost: ${round(monthly_cost,2)}")