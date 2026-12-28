
"""
WRITEGENIUS AI
Intelligent AI Writing Assistant
Main Streamlit Application
"""

import os
from datetime import datetime

import streamlit as st
from google import genai
from google.genai import types

from prompts import (
    PERSONAS,
    TASK_INSTRUCTIONS,
    build_prompt
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="WriteGenius AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS DESIGN
# ==========================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap'
);

.stApp {
    background:
    radial-gradient(
        ellipse at 80% 0%,
        #29234e 0%,
        #111526 42%,
        #0c1020 100%
    );

    color: #edf0ff;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #171b2e,
        #111526
    );

    border-right: 1px solid rgba(255,255,255,.09);
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
}

.hero {
    padding: 30px;
    border: 1px solid rgba(177,151,255,.22);
    border-radius: 24px;

    background: linear-gradient(
        115deg,
        rgba(115,83,220,.25),
        rgba(41,53,91,.35)
    );

    box-shadow: 0 18px 60px rgba(0,0,0,.18);
    margin-bottom: 22px;
}

.eyebrow {
    color: #c2afff;
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: 11px;
    font-weight: 800;
}

.hero h1 {
    font-size: 38px;
    color: white;
    margin: 10px 0;
}

.hero p {
    color: #bdc4df;
    font-size: 15px;
}

.metric {
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.09);
    padding: 18px;
    border-radius: 17px;
}

.metric .num {
    font-size: 26px;
    font-weight: 800;
    color: #d5c8ff;
}

.metric .cap {
    color: #aeb6d0;
    font-size: 12px;
}

div.stButton > button {
    border-radius: 12px;

    background: linear-gradient(
        100deg,
        #7755df,
        #9a65e8
    );

    color: white;
    font-weight: 700;
    border: 1px solid rgba(190,166,255,.28);
    padding: .65rem 1.1rem;
}

div.stButton > button:hover {
    border-color: #d8c8ff;
    color: white;
    filter: brightness(1.08);
}

.stTextArea textarea,
.stTextInput input {
    background: #171c30 !important;
    color: #f2f2ff !important;
    border-color: #353b58 !important;
    border-radius: 11px !important;
}

hr {
    border-color: rgba(255,255,255,.09);
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "generated" not in st.session_state:
    st.session_state.generated = ""


# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("## ✦ WriteGenius AI")

    st.caption("INTELLIGENT WRITING STUDIO")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Writing Studio",
            "Prompt Library",
            "Generation History",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### API Configuration")

    env_key = os.getenv("GEMINI_API_KEY", "")

    secret_key = ""

    try:
        secret_key = st.secrets.get(
            "GEMINI_API_KEY", ""
        )
    except Exception:
        pass

    api_key = (
        secret_key
        or env_key
        or st.text_input(
            "Gemini API Key",
            type="password"
        )
    )

    model_name = st.text_input(
        "Model Name",
        value=os.getenv(
            "GEMINI_MODEL",
            "gemini-3.1-flash"
        )
    )

    st.caption(
        "Your API key is used only for API requests."
    )


# ==========================================
# 5. WRITING STUDIO
# ==========================================

if page == "Writing Studio":

    st.markdown("""
    <div class="hero">

        <div class="eyebrow">
            YOUR IDEAS, REFINED BY AI
        </div>

        <h1>
            Make every word work harder.
        </h1>

        <p>
            Create blogs, professional emails,
            clear code explanations and social media
            content in one intelligent workspace.
        </p>

    </div>
    """, unsafe_allow_html=True)

    # Dashboard statistics

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("04", "Writing Tools"),
        ("05", "AI Personas"),
        ("∞", "Creative Possibilities"),
        ("01", "Unified Workspace")
    ]

    for col, (number, caption) in zip(
        [col1, col2, col3, col4],
        metrics
    ):

        with col:

            st.markdown(
                f"""
                <div class="metric">
                    <div class="num">{number}</div>
                    <div class="cap">{caption}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    left, right = st.columns(
        [1.12, 0.88],
        gap="large"
    )

    with left:

        st.markdown("### ✍️ Create Something")

        task = st.selectbox(
            "Choose your writing tool",
            list(TASK_INSTRUCTIONS.keys())
        )

        if task == "Code Explainer":

            user_content = st.text_area(
                "Paste your programming code",
                height=220,
                placeholder="Paste your Python, Java or JavaScript code..."
            )

        elif task == "Email Drafter":

            user_content = st.text_area(
                "What should your email communicate?",
                height=180,
                placeholder="Example: Request an internship update..."
            )

        elif task == "Social Media Writer":

            user_content = st.text_area(
                "Describe your social media post",
                height=180,
                placeholder="Example: Announce a college coding event..."
            )

        else:

            user_content = st.text_area(
                "Enter your blog topic or brief",
                height=180,
                placeholder="Example: Importance of Artificial Intelligence..."
            )

        st.markdown("### ⚙️ Customize Your Output")

        a, b = st.columns(2)

        with a:

            tone = st.selectbox(
                "Writing Tone",
                [
                    "Professional",
                    "Friendly",
                    "Informative",
                    "Persuasive",
                    "Creative",
                    "Academic"
                ]
            )

            audience = st.text_input(
                "Target Audience",
                "General Audience"
            )

            persona = st.selectbox(
                "Choose AI Persona",
                list(PERSONAS.keys())
            )

        with b:

            length = st.selectbox(
                "Content Length",
                ["Short", "Medium", "Long"]
            )

            output_format = st.selectbox(
                "Output Format",
                [
                    "Markdown",
                    "Plain text",
                    "Bullet points",
                    "HTML"
                ]
            )

            temperature = st.slider(
                "Creativity Level",
                min_value=0.0,
                max_value=1.0,
                value=0.65,
                step=0.05
            )

        generate = st.button(
            "✦ Generate Content",
            use_container_width=True
        )

    with right:

        st.markdown("### ✨ Your Writing Canvas")

        st.info(
            """
            Your generated content will appear here.

            1. Choose a writing tool.
            2. Enter your topic or content.
            3. Select your preferred AI persona.
            4. Adjust creativity and formatting.
            5. Click Generate Content.
            """
        )

        st.caption(
            "Tip: Specific instructions usually produce better results."
        )

    # ======================================
    # 6. AI CONTENT GENERATION
    # ======================================

    if generate:

        if not user_content.strip():

            st.warning(
                "Please enter some text before generating."
            )

        elif len(user_content) > 20000:

            st.error(
                "Input is too long. Please keep it below 20,000 characters."
            )

        elif not api_key:

            st.error(
                "Please enter your Gemini API key in the sidebar."
            )

        else:

            prompt = build_prompt(
                task,
                user_content,
                tone,
                audience,
                length,
                output_format,
                persona
            )

            try:

                with st.spinner(
                    "WriteGenius AI is creating your content..."
                ):

                    client = genai.Client(
                        api_key=api_key
                    )

                    response = client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=float(temperature),
                            max_output_tokens=(
                                2500 if length == "Long"
                                else 1400
                            )
                        )
                    )

                    result = (
                        response.text or ""
                    ).strip()

                if not result:

                    st.error(
                        "The AI returned an empty response. Please try again."
                    )

                else:

                    st.session_state.generated = result

                    st.session_state.history.insert(
                        0,
                        {
                            "time": datetime.now().strftime(
                                "%d %b %Y, %I:%M %p"
                            ),
                            "task": task,
                            "input": user_content[:180],
                            "output": result
                        }
                    )

                    st.success(
                        "Your content has been generated successfully!"
                    )

            except Exception as error:

                st.error(
                    f"Generation failed: {error}"
                )

                st.info(
                    "Check your API key, model name, internet connection and API quota."
                )

    # ======================================
    # 7. DISPLAY GENERATED CONTENT
    # ======================================

    if st.session_state.generated:

        st.divider()

        st.markdown("## Generated Result")

        st.markdown(
            st.session_state.generated
        )

        st.download_button(
            "⬇ Download as Markdown",
            data=st.session_state.generated,
            file_name="writegenius_output.md",
            mime="text/markdown"
        )

        st.download_button(
            "⬇ Download as Text",
            data=st.session_state.generated,
            file_name="writegenius_output.txt",
            mime="text/plain"
        )


# ==========================================
# 8. PROMPT LIBRARY
# ==========================================

elif page == "Prompt Library":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">PROMPT ENGINEERING</div>
        <h1>AI Persona Library</h1>
        <p>Explore reusable instructions for different AI personalities.</p>
    </div>
    """, unsafe_allow_html=True)

    for name, prompt in PERSONAS.items():

        with st.expander(name):

            st.write(prompt)

            st.code(
                prompt,
                language="text"
            )

    st.markdown("### Prompt Design Formula")

    st.code(
        "Role + Task + Context + Audience + Constraints + Output Format",
        language="text"
    )


# ==========================================
# 9. GENERATION HISTORY
# ==========================================

elif page == "Generation History":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">YOUR WORKSPACE</div>
        <h1>Generation History</h1>
        <p>Review your previously generated content during this session.</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.history:

        st.info(
            "No generated content yet. Create your first result in Writing Studio."
        )

    else:

        if st.button("Clear History"):

            st.session_state.history = []

            st.rerun()

        for item in st.session_state.history:

            with st.expander(
                f"{item['task']} | {item['time']}"
            ):

                st.caption("Original Input")

                st.write(item["input"])

                st.markdown("Generated Content")

                st.markdown(item["output"])


# ==========================================
# 10. ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">WEEK 1 MINI PROJECT</div>
        <h1>About WriteGenius AI</h1>
        <p>An intelligent AI-powered writing assistant built using Python and Gemini API.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### Project Overview

    WriteGenius AI is an interactive writing assistant
    designed to help users create different types of content.

    ### Main Features

    - AI Blog Writer
    - Professional Email Drafter
    - Programming Code Explainer
    - Social Media Content Generator
    - Five AI Personas
    - Temperature Controls
    - Output Formatting
    - Content Download
    - Generation History

    ### Technologies Used

    - Python
    - Streamlit
    - Google Gemini API
    - Hugging Face Transformers

    ### Responsible AI

    AI-generated content may contain incorrect information.
    Users should verify important facts, figures, references
    and programming code before using generated outputs.

    ### Project Purpose

    This project demonstrates prompt engineering,
    LLM API integration and interactive application development.
    """)
