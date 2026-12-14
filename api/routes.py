from fastapi import APIRouter, HTTPException

from api.schemas import ChatRequest
from database.db import delete_report, get_report, get_report_history
from modules.chatbot import answer_question

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    report = get_report(request.report_id) if request.report_id else None
    context = report["extracted_text"] if report else ""
    filename = report["filename"] if report else "No selected report"
    return {
        "response": answer_question(
            context,
            request.question,
            request.conversation_history,
            filename,
        )
    }


@router.get("/report-history")
def report_history():
    return {"reports": get_report_history()}


@router.get("/report/{report_id}")
def report(report_id: int):
    result = get_report(report_id)
    if not result:
        raise HTTPException(status_code=404, detail="Report not found")
    return result


@router.delete("/report/{report_id}")
def report_delete(report_id: int):
    delete_report(report_id)
    return {"deleted": True, "report_id": report_id}
