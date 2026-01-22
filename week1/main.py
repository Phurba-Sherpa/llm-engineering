import os

from dotenv import load_dotenv
from openai import OpenAI
from typing_extensions import override

# load into os.env
load_dotenv(override=True)
model = "meta-llama/llama-3.3-70b-instruct:free"

# once loaded read of os.env
api_key = os.getenv("OPENROUTER_API_KEY")
base_url = os.getenv("BASE_URL")

# Check the key
if not api_key:
    print(
        "No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!"
    )
elif not api_key.startswith("sk-or-"):
    print(
        "An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook"
    )
elif api_key.strip() != api_key:
    print(
        "An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook"
    )

message = "hello, This is my first ever message to you."
messages = [{"role": "user", "content": message}]

openai = OpenAI(base_url=base_url, api_key=api_key)

response = openai.chat.completions.create(model=model, messages=messages)

print(response.choices[0].message.content)
