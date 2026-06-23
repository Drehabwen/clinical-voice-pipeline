from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from clinical_voice_pipeline import extract_record  # noqa: E402


SAMPLE_TRANSCRIPT = (
    "patient name: demo patient. gender: female. age: 12. "
    "chief complaint: back asymmetry noticed for three months. "
    "present illness: parent reports uneven shoulders after school screening. "
    "past history: no surgery. allergies: none. "
    "physical exam: mild trunk rotation during forward bend test. "
    "assessment: posture asymmetry needs follow-up. "
    "plan: schedule imaging review and home exercise education."
)


def main() -> None:
    record = extract_record(SAMPLE_TRANSCRIPT)
    print(json.dumps(record.to_dict(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
