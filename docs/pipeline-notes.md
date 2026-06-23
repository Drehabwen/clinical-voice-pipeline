# Pipeline Notes

## Input Assumption

The pipeline starts from ASR transcript text rather than raw audio. This keeps provider-specific ASR details separate from clinical structuring logic.

## Baseline Method

The current baseline is deliberately simple:

1. Normalize punctuation and whitespace.
2. Detect section labels.
3. Extract text spans into a typed record.
4. Validate missing fields before export.

This creates a transparent baseline before adding LLM extraction or medical entity recognition.

## Privacy

Do not commit real patient audio, transcripts, or exported records. Use synthetic examples only.

## Safety

Structured output should be reviewed by a clinician before it enters any real medical record system.
