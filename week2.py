from transformers import pipeline, set_seed
generator = pipeline("text-generation", model="openai-community/gpt2")
set_seed(42)
result = generator("how to make tuna sandwich " , max_length=70, do_sample=True, temperature=0.8, top_p=0.6,top_k=50,repetition_penalty=1.1)
print(result[0]['generated_text'])