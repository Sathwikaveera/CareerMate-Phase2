
from pathlib import Path
import sys
import io

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = BASE_DIR / "frontend"

sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, str(BASE_DIR))

from intent_recognition import recognize_intent
from dialogue_manager import get_response, clear_conversation
from inference_demo import run_all_tests, run_one, DEMO_QUERIES

from backend.matcher import calculate_match

app = FastAPI(title="CareerMate Phase 2")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
async def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        message = request.message.strip()

        if not message:
            raise HTTPException(
                status_code=400,
                detail="Please enter a message."
            )

        intent = recognize_intent(message)
        answer = get_response(message, intent)

        return {
            "response": answer,
            "intent": intent
        }

    except HTTPException:
        raise
    except Exception as error:
        print("CHAT ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.post("/clear-chat")
async def clear_chat():
    clear_conversation()
    return {"message": "Conversation cleared."}


@app.post("/resume-match")
async def resume_match_endpoint(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    try:
        if not resume.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a PDF resume."
            )

        content = await resume.read()
        reader = PdfReader(io.BytesIO(content))

        resume_text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract readable text from the PDF."
            )

        result = calculate_match(resume_text, job_description)

        return result

    except HTTPException:
        raise
    except Exception as error:
        print("RESUME ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.get("/inference-demo")
async def inference_demo():
    """Return the three selected demonstrations and ten-query comparison."""
    all_results = run_all_tests()
    selected_ids = {1, 4, 6}
    return {
        "title": "CareerMate Phase 2 Inference Demonstration",
        "demonstrations": [row for row in all_results if row["id"] in selected_ids],
        "ten_query_results": all_results,
        "note": "Results are based only on the facts and rules currently in knowledge_base.py."
    }


@app.get("/inference-demo/{query_id}")
async def inference_demo_query(query_id: int):
    """Return forward/backward trees for one of the ten test queries."""
    item = next((q for q in DEMO_QUERIES if q["id"] == query_id), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Query ID must be between 1 and 10.")
    return {
        "forward": run_one(item, "forward"),
        "backward": run_one(item, "backward")
    }


app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR), html=True),
    name="frontend"
)
