from transformers import T5Tokenizer, T5ForConditionalGeneration

model = "t5-small"
tokenizer = T5Tokenizer.from_pretrained(model)
model = T5ForConditionalGeneration.from_pretrained(model)

# Input text to summarize
text = """
Artificial Intelligence (AI) is a branch of computer science that aims to create machines 
that can perform tasks that would typically require human intelligence. These tasks include 
learning, reasoning, problem-solving, perception, and language understanding.
"""

def summarizer(text, max_length=500, min_length=10):
    input_text = "summarize: " + text
    inputs = tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)

    # Generate summary
    summary_ids = model.generate(inputs, max_length=max_length, min_length=min_length, length_penalty=2.0, num_beams=4, early_stopping=True)
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    
    return summary

if __name__ == "__main__":
    s = len(text)
    print("Summary:", summarizer(text, ))
