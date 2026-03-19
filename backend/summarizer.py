from transformers import pipeline
from utils import chunk_text

summarizer = pipeline(
    "summarization",
    model="sanatann/legal-summarizer-bart"
)

def summarize_text(text):
    chunks = chunk_text(text)
    summaries = []

    for chunk in chunks:
        result = summarizer(chunk, max_length=150, min_length=40)
        summaries.append(result[0]['summary_text'])

    return " ".join(summaries)