# NexPhase AI — Personalized VARK Study Assistant

NexPhase AI is a Flask web application that transforms engineering syllabi (via pasted text or PDF upload) into personalized study modules across all **4 VARK learning profiles**: **Visual (V)**, **Audio (A)**, **Reading/Writing (R)**, and **Kinesthetic (K)**.

## Features
- **All 4 VARK Profiles:** Supports Visual diagrams, Audio walkthroughs, Reading takeaways, and Kinesthetic hands-on labs.
- **Flexible Syllabus Input:** Parses structured `Unit` syllabi, bulleted lists, plain paragraphs, or uploaded `.pdf` files (`PyPDF2`).
- **Optional Google Gemini Integration:** Automatically uses `GEMINI_API_KEY` when configured, with a deterministic offline VARK engine fallback.
- **Unit Tested:** Includes `unittest` test coverage in `tests/test_nexphase.py`.

## Quick Start
```bash
pip install -r requirements.txt
# Optional: set GEMINI_API_KEY=your_key
python app.py
```
Open `http://127.0.0.1:5000` in your browser.

## Run Tests
```bash
python -m unittest discover -s tests -v
```

## Author
**Dude Aravind** — [GitHub](https://github.com/novaknightx)
