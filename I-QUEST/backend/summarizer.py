from transformers import pipeline

# Load once (VERY IMPORTANT)
summarizer = pipeline(
    "summarization",
    model="t5-small",
    tokenizer="t5-small"
)

def summarize_email(text, max_length=60):
    """
    Generate a short summary for an email
    """
    # T5 expects "summarize:" prefix
    input_text = "summarize: " + text.strip().replace("\n", " ")

    summary = summarizer(
        input_text,
        max_length=max_length,
        min_length=20,
        do_sample=False
    )

    return summary[0]["summary_text"]
 