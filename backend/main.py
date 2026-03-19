from fastapi import FastAPI, UploadFile, File
from summarizer import summarize_text
from extractor import extract_pdf, extract_image
from risk import risk_score

app = FastAPI()

@app.post("/analyze/")
async def analyze(file: UploadFile = File(...)):

    if file.filename.endswith(".pdf"):
        text = extract_pdf(file.file)
    else:
        text = extract_image(file.file)

    summary = summarize_text(text)
    score, risks = risk_score(text)

    return {
        "summary": summary,
        "risk_score": score,
        "risk_keywords": risks
    }