from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class MedicalValue(BaseModel):
    test_name: str = "Unknown test"
    result: Optional[float | str] = None
    unit: Optional[str] = None
    reference_range: Optional[str] = None
    status: str = "Reference range not supplied"


class ReportRecord(BaseModel):
    report_id: Optional[int] = None
    filename: str
    upload_date: str = Field(default_factory=lambda: datetime.now().isoformat())
    extracted_text: str = ""
    analysis_summary: str = ""
    medical_values: list[MedicalValue] = Field(default_factory=list)
