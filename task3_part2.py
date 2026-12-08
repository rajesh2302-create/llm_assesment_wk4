from transformers import pipeline

# 1. Encoder-Only (BERT - Fill Mask)
fill_mask = pipeline("fill-mask", model="bert-base-uncased")
print("BERT Fill-Mask:", fill_mask("The capital of India is [MASK].")[0]["sequence"])

# 2. Decoder-Only (GPT-2 - Text Generation)
generator = pipeline("text-generation", model="gpt2")
print("GPT-2 Generation:", generator("Artificial intelligence will", max_new_tokens=15)[0]["generated_text"])