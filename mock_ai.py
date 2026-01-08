def generate_learning_content(syllabus, style):
    units = syllabus.split("Unit")
    response = []

    for i, unit in enumerate(units[1:], start=1):
        lines = unit.strip().split("\n")
        title = lines[0]
        topics = []

        for line in lines[1:]:
            if line.strip():
                topics.extend(line.split(","))

        response.append(format_unit(i, title, topics, style))

    return "\n\n".join(response)


def format_unit(unit_no, title, topics, style):
    content = f"UNIT {unit_no}: {title}\n\n"

    for topic in topics:
        topic = topic.strip()
        if not topic:
            continue

        if style == "visual":
            explanation = (
                f"{topic}:\n"
                f"Think of this like a flow diagram. Input enters a system, "
                f"passes through logical blocks, and produces an output.\n"
            )

        elif style == "audio":
            explanation = (
                f"{topic}:\n"
                f"Let’s understand this step by step. First, imagine a real-world scenario. "
                f"Now connect that scenario to how {topic} works in engineering.\n"
            )

        else:  # reading
            explanation = (
                f"{topic}:\n"
                f"Definition: Explanation of {topic}.\n"
                f"Example: Practical engineering use case.\n"
            )

        content += explanation + "\n"

    return content
