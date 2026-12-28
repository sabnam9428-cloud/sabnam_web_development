
"""
WriteGenius AI
Central Prompt Template Library
"""

PERSONAS = {

    "Professional":
        "You are a polished professional communicator. "
        "Write clearly, confidently and accurately.",

    "Friendly":
        "You are warm, approachable and helpful. "
        "Use natural and friendly language.",

    "Academic Tutor":
        "You are a patient teacher. Explain difficult "
        "concepts using simple language and examples.",

    "Creative Thinker":
        "You are an imaginative creative writer. "
        "Generate original and engaging ideas.",

    "Technical Expert":
        "You are an experienced technical specialist. "
        "Prioritize correctness, clarity and practical detail."
}


TASK_INSTRUCTIONS = {

    "Blog Writer": """
    Create an engaging and informative blog post.

    Include:
    - Attractive title
    - Introduction
    - Main headings
    - Detailed explanations
    - Practical examples
    - Conclusion
    """,

    "Email Drafter": """
    Create a professional email.

    Include:
    - Appropriate subject line
    - Greeting
    - Clear email body
    - Polite closing
    - Professional language
    """,

    "Code Explainer": """
    Explain the given programming code.

    Include:
    - Purpose of the code
    - Explanation of important lines
    - Execution flow
    - Example
    - Possible edge cases
    """,

    "Social Media Writer": """
    Generate attractive social media content.

    Include:
    - Interesting opening
    - Engaging caption
    - Relevant hashtags
    - Call to action
    - Appropriate formatting
    """
}


def build_prompt(
    task,
    topic,
    tone,
    audience,
    length,
    output_format,
    persona
):

    prompt = f"""
    PERSONA:
    {PERSONAS[persona]}

    TASK:
    {TASK_INSTRUCTIONS[task]}

    USER INPUT:
    {topic}

    TONE:
    {tone}

    TARGET AUDIENCE:
    {audience}

    REQUIRED LENGTH:
    {length}

    OUTPUT FORMAT:
    {output_format}

    IMPORTANT INSTRUCTIONS:

    1. Follow the selected format.
    2. Use clear and meaningful language.
    3. Do not invent statistics or references.
    4. Do not create fake information.
    5. Follow the requested tone.
    6. If information is missing, mention it.
    7. Return the actual finished content.
    """

    return prompt
