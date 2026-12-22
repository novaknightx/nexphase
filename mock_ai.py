import json
import os
import re
import urllib.request


def _parse_units(syllabus: str) -> list[tuple[str, list[str]]]:
    text = (syllabus or "").strip()
    if not text:
        return []

    # Case 1: Explicit "Unit X" sections
    if re.search(r"\bunit\b", text, flags=re.IGNORECASE):
        chunks = re.split(r"(?i)\bunit\b", text)
        parsed = []
        for chunk in chunks[1:]:
            lines = [line.strip() for line in chunk.splitlines() if line.strip()]
            if not lines:
                continue
            title = re.sub(r"^[\d:\-\s]+", "", lines[0]).strip() or "Core Concepts"
            topics = []
            for line in lines[1:]:
                topics.extend([t.strip(" -*\t") for t in line.split(",") if t.strip(" -*\t")])
            if not topics:
                topics = [title]
            parsed.append((title, topics))
        if parsed:
            return parsed

    # Case 2: Generic lines / comma-separated topics / plain paragraphs
    lines = [line.strip(" -*\t") for line in text.splitlines() if line.strip()]
    topics = []
    for line in lines:
        if "," in line and len(line) < 180:
            topics.extend([t.strip() for t in line.split(",") if t.strip()])
        else:
            topics.append(line)
    return [("Study Module", topics or [text])]


def _gemini_generate(syllabus: str, style: str) -> str | None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    prompt = (
        f"Transform this syllabus into a clear, practical {style.upper()} (VARK) study module "
        f"with concise bullet points and engineering examples:\n\n{syllabus[:4000]}"
    )
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.0-flash:generateContent?key={api_key}"
    )
    req = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"}, method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return None


def generate_learning_content(syllabus: str, style: str) -> str:
    text = (syllabus or "").strip()
    if not text:
        return "Please paste a syllabus or upload a PDF to generate personalized VARK content."

    ai_result = _gemini_generate(text, style)
    if ai_result:
        return ai_result

    units = _parse_units(text)
    response = []
    for i, (title, topics) in enumerate(units, start=1):
        response.append(format_unit(i, title, topics, style))
    return "\n\n".join(response)


def format_unit(unit_no: int, title: str, topics: list[str], style: str) -> str:
    normalized = (style or "reading").strip().lower()
    content = f"UNIT {unit_no}: {title} [{normalized.upper()} MODE]\n\n"

    for topic in topics:
        topic = topic.strip()
        if not topic:
            continue

        if normalized == "visual":
            explanation = (
                f"{topic}:\n"
                f"  [Input / Concept] -> [Core Mechanism of {topic}] -> [Real System Output]\n"
                f"  Visual Map: Sketch a block diagram showing dependencies and data flow for {topic}.\n"
            )
        elif normalized == "audio":
            explanation = (
                f"{topic}:\n"
                f"  Voice Walkthrough: Imagine explaining {topic} aloud to a teammate in 60 seconds.\n"
                f"  Start with the problem it solves, then walk step by step through how it works.\n"
            )
        elif normalized == "kinesthetic":
            explanation = (
                f"{topic}:\n"
                f"  Hands-On Lab: Build a minimal working snippet or prototype demonstrating {topic}.\n"
                f"  Experiment by changing one input/constraint and observing the output behavior.\n"
            )
        else:  # reading
            explanation = (
                f"{topic}:\n"
                f"  Key Definition: Core principles and terminology behind {topic}.\n"
                f"  Engineering Takeaway: Document 3 bullet summary points and 1 real-world use case.\n"
            )

        content += explanation + "\n"

    return content.rstrip()
