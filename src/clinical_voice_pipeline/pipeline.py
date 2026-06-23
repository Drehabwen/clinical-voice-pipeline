from __future__ import annotations

from dataclasses import asdict, dataclass
import re


@dataclass
class ClinicalRecord:
    patient_name: str = ""
    gender: str = ""
    age: str = ""
    chief_complaint: str = ""
    present_illness: str = ""
    past_history: str = ""
    allergies: str = ""
    physical_exam: str = ""
    assessment: str = ""
    plan: str = ""

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


SECTION_ALIASES = {
    "patient_name": ["patient name", "name", "姓名", "患者姓名"],
    "gender": ["gender", "sex", "性别"],
    "age": ["age", "年龄"],
    "chief_complaint": ["chief complaint", "主诉"],
    "present_illness": ["present illness", "history of present illness", "现病史"],
    "past_history": ["past history", "medical history", "既往史"],
    "allergies": ["allergy", "allergies", "过敏史"],
    "physical_exam": ["physical exam", "exam", "体格检查", "查体"],
    "assessment": ["assessment", "diagnosis", "诊断", "评估"],
    "plan": ["plan", "treatment plan", "治疗建议", "处理"],
}


def normalize_transcript(text: str) -> str:
    """Normalize whitespace and common punctuation for ASR transcripts."""
    normalized = text.replace("：", ":").replace("，", ",").replace("。", ".")
    normalized = re.sub(r"\s+", " ", normalized)
    normalized = re.sub(r"\s*:\s*", ": ", normalized)
    return normalized.strip()


def _find_section(text: str, aliases: list[str]) -> str:
    escaped = [re.escape(alias) for alias in aliases]
    pattern = rf"(?:{'|'.join(escaped)})\s*:\s*(.+?)(?=(?:\s+[A-Za-z ]{{2,30}}:|\s+[\u4e00-\u9fff]{{2,8}}:)|$)"
    match = re.search(pattern, text, flags=re.IGNORECASE)
    return match.group(1).strip(" .;") if match else ""


def extract_record(transcript: str) -> ClinicalRecord:
    """Extract a structured clinical record from one transcript string."""
    text = normalize_transcript(transcript)
    values = {
        field: _find_section(text, aliases)
        for field, aliases in SECTION_ALIASES.items()
    }
    return ClinicalRecord(**values)
