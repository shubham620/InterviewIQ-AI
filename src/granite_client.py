import os

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference


load_dotenv()

API_KEY = os.getenv("WATSONX_API_KEY")
PROJECT_ID = os.getenv("WATSONX_PROJECT_ID")
WATSONX_URL = os.getenv("WATSONX_URL")


def get_granite_model():
    if not API_KEY or not PROJECT_ID or not WATSONX_URL:
        raise ValueError(
            "Missing IBM watsonx credentials. Check your .env file."
        )

    credentials = Credentials(
        url=WATSONX_URL,
        api_key=API_KEY
    )

    model = ModelInference(
        model_id="ibm/granite-4-h-small",
        credentials=credentials,
        project_id=PROJECT_ID
    )

    return model


def generate_text(prompt: str) -> str:
    model = get_granite_model()

    messages = [
        {
            "role": "system",
            "content": (
                "You are InterviewIQ AI, a professional AI interview coach. "
                "Give clear, relevant, and concise interview guidance."
            )
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = model.chat(
        messages=messages,
        params={
            "max_tokens": 1200,
            "temperature": 0.2
        }
    )

    return response["choices"][0]["message"]["content"]