
"""
WriteGenius AI
Assignment 1: 20 Optimized Prompts
"""

PROMPTS = {
    "Summarization": [
        """Summarize the following text in exactly 5 bullet points.
        Preserve important facts, names, dates and numbers.
        Do not add information that is not present in the text.

        Text: [PASTE TEXT]""",

        """Create a 100-word executive summary for a manager.
        Include the main problem, important findings and conclusion.

        Text: [PASTE TEXT]""",

        """Explain the following article to a beginner in 6 simple sentences.
        Define difficult technical terms and preserve the original meaning.

        Article: [PASTE TEXT]""",

        """Compare the following two passages.
        Present similarities, differences and unique points in a table.
        Use only information from the passages.

        Passage A: [TEXT]
        Passage B: [TEXT]""",

        """Convert these meeting notes into three sections:
        1. Decisions
        2. Action items
        3. Open questions

        Mention missing deadlines or owners as Not specified.

        Notes: [PASTE NOTES]"""
    ],

    "Code Generation": [
        """Write a Python 3 function to perform [TASK].
        Include type hints, comments, input validation and three examples.
        Explain time and space complexity.""",

        """Create a responsive HTML, CSS and JavaScript component
        for [PURPOSE]. Use semantic HTML, accessible labels,
        keyboard support and mobile-friendly styling.""",

        """Implement [ALGORITHM] in Java.
        Explain the approach, provide complete code,
        mention time and space complexity, and test edge cases.""",

        """Debug the following code.
        First identify the exact error and its cause.
        Then provide the corrected code.
        Do not rewrite unrelated parts.

        Code: [PASTE CODE]
        Error: [PASTE ERROR]""",

        """Review the following code for correctness, readability,
        security and performance.
        Return a table containing issue, severity and suggested fix.

        Code: [PASTE CODE]"""
    ],

    "Analysis": [
        """Analyze [TOPIC] for a beginner.
        Include three advantages, three limitations,
        important facts and a short conclusion.
        Separate facts from assumptions.""",

        """Compare OPTION A and OPTION B using:
        Cost, complexity, reliability, scalability and learning curve.
        Give each a score from 1 to 5 and explain the scores.""",

        """Analyze the following dataset.
        Identify trends, unusual values and possible explanations.
        Clearly mention what cannot be concluded.

        Data: [PASTE DATA]""",

        """Evaluate the following argument.
        Identify the main claim, supporting evidence,
        assumptions, counterarguments and improvements.

        Argument: [PASTE ARGUMENT]""",

        """Create a project plan for [GOAL].
        Include milestones, deliverables, dependencies,
        possible risks and acceptance criteria."""
    ],

    "Creative Writing": [
        """Write a 600-word blog post about [TOPIC].
        Include an engaging title, introduction,
        logical headings, examples and conclusion.
        Audience: [AUDIENCE]""",

        """Write a professional email to [RECIPIENT]
        about [PURPOSE].
        Keep it under 150 words.
        Include a subject, greeting, body and closing.""",

        """Create five social media captions for [TOPIC].
        Give each caption a different opening.
        Include a natural call to action and relevant hashtags.""",

        """Write a short story about [IDEA].
        Include a beginning, conflict and satisfying ending.
        Use an engaging and hopeful tone.
        Keep it under 500 words.""",

        """Rewrite the following text in a [FORMAL/FRIENDLY/CONFIDENT] tone.
        Preserve all facts and original meaning.
        Return only the rewritten text.

        Text: [PASTE TEXT]"""
    ]
}


def main():
    print("=" * 60)
    print("       WRITEGENIUS AI - OPTIMIZED PROMPT LIBRARY")
    print("=" * 60)

    count = 1

    for category, prompts in PROMPTS.items():
        print(f"\n\n### {category.upper()} ###")

        for prompt in prompts:
            print(f"\nPrompt {count}:")
            print(prompt)
            count += 1

    print("\nTotal optimized prompts:", count - 1)


if __name__ == "__main__":
    main()
