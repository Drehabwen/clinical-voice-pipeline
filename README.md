# Clinical Voice Pipeline

Technical experiments for converting clinical dictation into structured medical records.

This repository focuses on the pipeline layer behind voice-to-record products:

```text
speech transcript
-> text normalization
-> section detection
-> clinical field extraction
-> validation
-> export-ready structured record
```

It is a research and engineering scaffold, not a medical device.

## Scope

- Provider-neutral ASR transcript processing
- Rule-based section extraction baseline
- Data schema for structured clinical notes
- Safety and privacy notes for dictated patient content
- Examples that can later be replaced with ASR provider output

## Quick Start

```bash
python examples/structure_note.py
```

## Repository Layout

```text
src/clinical_voice_pipeline/
  pipeline.py       # normalization and extraction baseline
docs/
  pipeline-notes.md # design assumptions and safety notes
examples/
  structure_note.py # minimal demo
```

## Related Products

- [Deeprehab-MedVoice-AI](https://github.com/Drehabwen/Deeprehab-MedVoice-AI)
- [Rehab](https://github.com/Drehabwen/Rehab)

## License

MIT
