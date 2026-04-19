from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from logic import chatbot_response
from utils import web_search
from PyPDF2 import PdfReader
import io
from voice import get_voice_input

app = FastAPI()

# -------- CHAT MODEL --------
class Query(BaseModel):
    text: str


# -------- CHAT ENDPOINT --------
@app.post("/chat")
def chat(query: Query):
    result = chatbot_response(query.text)

    if result:
        return {"response": result}

    # fallback to web
    web_result = web_search(query.text)
    return {"response": web_result}


# -------- VOICE INPUT ENDPOINT --------
@app.get("/voice")
def voice_chat():
    text = get_voice_input()

    if not text:
        return {"response": "No voice input detected"}

    result = chatbot_response(text)

    if result:
        return {"input": text, "response": result}

    return {"input": text, "response": web_search(text)}


# -------- FILE UPLOAD ENDPOINT --------
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename.lower()
    content = await file.read()

    # ✅ Validation first
    if not (filename.endswith(".pdf") or filename.endswith(".png") or filename.endswith(".jpg") or filename.endswith(".txt")):
        return {"response": "Only PDF, TXT, and image files are allowed."}

    # 📄 TXT handling
    if filename.endswith(".txt"):
        text = content.decode("utf-8", errors="ignore")
        return {"response": f"Extracted Text:\n{text[:500]}"}

    # 📄 PDF handling
    if filename.endswith(".pdf"):
        pdf = PdfReader(io.BytesIO(content))
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""

        return {"response": f"Extracted Text:\n{text[:500]}"}

    # 🖼️ Image handling
    if filename.endswith(".png") or filename.endswith(".jpg"):
        return {"response": f"Image '{file.filename}' uploaded successfully!"}

    return {"response": "Something went wrong"}