# DevOps / Waterfall / Agile — 10 Mark Q&A (English)

English version of 10-mark exam questions and answers, with diagrams.

## Contents

- `DevOps_Waterfall_Agile_English_10Mark_QA.pdf` — the finished PDF (8 pages)
- `generate_english_pdf.py` — Python script used to generate the PDF and diagrams
- `diagrams_en/` — source diagram images

## Topics

1. **DevOps Life Cycle** — 8 phases (Plan, Code, Build, Test, Release, Deploy, Operate, Monitor) with infinity-loop diagram, tools and examples
2. **DevOps 7Cs** — Continuous Development, Integration, Testing, Deployment/Delivery, Feedback, Monitoring, Operations
3. **Waterfall Model** — phases, tools, advantages and disadvantages
4. **Agile Model** — phases, Sprints/User Stories, tools, advantages and disadvantages

## Regenerate the PDF

Requires Python with `reportlab`, `matplotlib`, `pillow` and `numpy`:

```bash
pip install reportlab matplotlib pillow numpy
python generate_english_pdf.py
```
