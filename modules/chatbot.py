from modules.groq_client import GroqClient, GroqUnavailableError
from prompts.chatbot_prompt import CHATBOT_PROMPT


def answer_question(report_context, question, conversation_history=None, filename="Selected report"):
    history = conversation_history or []
    lines = []
    for turn in history[-8:]:
        lines.append(f"User: {turn.get('user_message', turn.get('user', ''))}")
        lines.append(f"Assistant: {turn.get('ai_response', turn.get('assistant', ''))}")
    prompt = CHATBOT_PROMPT.format(
        filename=filename,
        report_context=(report_context or "")[:14000],
        conversation="\n".join(lines) or "No previous conversation.",
        question=question,
    )
    client = GroqClient()
    try:
        return client.complete(prompt, temperature=0.3)
    except GroqUnavailableError as exc:
        return (
            "I cannot answer this question reliably because the AI service is unavailable "
            f"and the uploaded context is limited.\n\n{exc}"
        )
