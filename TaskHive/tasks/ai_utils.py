"""
Small helper used for Part 5 of the assignment ("The AI Twist").

get_risk_assessment() sends the task's title + description to the
OpenAI API and asks for the top 2 risks of the project. If no API key
is configured, or the request fails for any reason (no internet, bad
key, rate limit, etc.), it returns a friendly placeholder instead of
crashing the whole page - so your app always keeps working.
"""

from django.conf import settings


def get_risk_assessment(title: str, description: str) -> str:
    api_key = settings.OPENAI_API_KEY

    if not api_key:
        return (
            "AI risk assessment is not enabled yet. Add your OPENAI_API_KEY "
            "in settings.py (or as an environment variable) to activate this "
            "feature."
        )

    try:
        # Imported here (not at the top of the file) so that the whole
        # project still runs even if the 'openai' package isn't installed -
        # it's only needed when this optional feature is actually used.
        from openai import OpenAI

        client = OpenAI(api_key=api_key)

        prompt = (
            f"Project title: {title}\n"
            f"Project description: {description}\n\n"
            "What are the top 2 risks for this project? "
            "Answer in 2 short numbered points, plain text, no more than "
            "25 words each."
        )

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150,
        )
        return response.choices[0].message.content.strip()

    except Exception as error:
        # Any failure (missing package, bad key, no internet, etc.)
        # falls back gracefully instead of showing a Django error page.
        return f"Could not generate an AI risk assessment right now ({error})."
