from src.granite_client import generate_text


prompt = """
You are an AI interview coach.

Give me 3 interview questions for a fresher
Machine Learning Engineer.

Keep the questions short.
"""


try:
    response = generate_text(prompt)

    print("\nIBM GRANITE RESPONSE\n")
    print(response)

except Exception as error:
    print("\nERROR\n")
    print(error)