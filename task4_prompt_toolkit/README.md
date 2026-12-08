
Task 4: Prompt Engineering Toolkit — Submission Summary


1. Prompt Classification Accuracy (15 Golden Tickets @ Temperature 0)


Prompt Version	Strategy Used	Accuracy	Observation
v1 (prompts/v1.txt)	Basic zero-shot instruction	0/15 (0%)	Returned conversational prose instead of parseable JSON.
v2 (prompts/v2.txt)	Role + Task + Constraints + JSON Format	11/15 (73%)	Strict JSON formatting worked; minor variance on subjective priority labels.
v3 (prompts/v3.txt)	Role + 3 Few-Shot Examples	10/15 (67%)	Consistent schema adherence; few-shot examples anchored category boundaries.


2. Chain-of-Thought (5 Word Problems)


Problem	Expected Answer	No-CoT Result	With CoT (Think step by step)
Q1 (Bakery cookies)	$85	$85	$85
Q2 (John & Mary ages)	12 years	12 years	12 years (included self-check step)
Q3 (Train average speed)	54.55 km/h	54.55 km/h	54.55 km/h
Q4 (100 machines widgets)	5 minutes	5 minutes	5 minutes
Q5 (Discounted shirt price)	$50	$50	$50


3. Sampling Comparison (Temperature & Top-P)

• Temperature 0.0 vs 0.7 vs 1.2: At 0.0, outputs stayed closely anchored to common sci-fi imagery ("dandelion in radioactive ash"). At 0.7 and 1.2, lexical diversity and creative details increased ("impossible neon-blue petal", "plasma-welding hand").
• Top-P 0.3 vs 0.95: Top-P 0.3 restricted token selection to high-probability, safer phrasing, while Top-P 0.95 sampled from a wider vocabulary tail for richer descriptions.


4. Structured Output & Pydantic Validation (5 Resumes)


Extraction Mode	Invalid Outputs	Valid Outputs	Takeaway
Plain Mode	5/5 (100% invalid)	0/5	Wraps JSON in markdown fences (```json) or extra text, failing strict model_validate_json().
JSON Mode (response_schema)	0/5 (0% invalid)	5/5 (100% valid)	Enforces exact {name, skills[], years_experience} types every time.
