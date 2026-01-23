from transformers import pipeline
from transformers.utils import logging

logging.set_verbosity_error()
# Load once (VERY IMPORTANT)
summarizer = pipeline(
    "summarization",
    model="t5-small",
    tokenizer="t5-small"
)

def summarize_email(text):
    """
    Generate a short summary for an email
    """
    # T5 expects "summarize:" prefix
    input_text = "summarize: " + text.strip().replace("\n", " ")

    summary = summarizer(
        input_text,
        max_new_tokens=30,
        min_length=20,
        truncation=True,
        do_sample=False
    )

    return summary[0]["summary_text"]
 