import os
import httpx
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"), http_client=httpx.Client(verify=False)
)

SYSTEM_PROMPT = """
Get the prompt instruction,
allways return ***only*** window's CLI command or commands.
but find a most suitable and valid for.
"""


def chat(message, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    messages.append({"role": "user", "content": message})


    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    app = gr.ChatInterface(
        fn=chat,
        title="AI Chat",
        description="OpenAI-powered chat",
    )
    app.launch()


if __name__ == "__main__":
    main()
