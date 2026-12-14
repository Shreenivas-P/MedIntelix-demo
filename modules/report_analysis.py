from modules.groq_client import GroqClient, GroqUnavailableError
from prompts.analysis_prompt import ANALYSIS_PROMPT
from modules.safety_validator import validate_ai_text


def analyze_report(extracted_text, medical_values):
    prompt = ANALYSIS_PROMPT.format(
        report_text=extracted_text[:12000],
        medical_values=repr(medical_values),
    )
    client = GroqClient()
    try:
        response = client.complete(prompt)
        return {"status": "success", "content": validate_ai_text(response)}
    except GroqUnavailableError as exc:
        observations = [
            f"{item.get('test_name')}: {item.get('result', 'Not provided')}"
            f"{(' ' + item['unit']) if item.get('unit') else ''}"
            f" — {item.get('status', 'Reference range not supplied')}"
            for item in medical_values
        ]
        fallback = (
            "### Medical Report Summary\n"
            "The report text was extracted successfully, but AI analysis is unavailable.\n\n"
            "### Medical Observations\n"
            + ("\n".join(observations) if observations else "No structured values were identified.")
            + "\n\n### Medical Terminology\n"
              "Interpretation of laboratory terms should be based on the laboratory-supplied reference ranges.\n\n"
              "### Important Information\n"
              "Missing values or unclear extraction were not guessed.\n\n"
              "### Overall Explanation\n"
              "This is an extraction-based summary, not a diagnosis. "
              "Please consult a qualified healthcare professional for clinical interpretation.\n\n"
              f"**AI service note:** {exc}"
        )
        return {"status": "fallback", "content": fallback}
