EXTRACTION_PROMPT = """
Extract medical test values from the report below.
Use only values explicitly present. Never infer or invent values.

Return a JSON array. Each item must use:
{{"test_name": "...", "result": "original value or null", "unit": "unit or null",
"reference_range": "original range or null", "status": "status or null"}}

Do not add commentary outside the JSON array.

Report text:
{report_text}
"""
