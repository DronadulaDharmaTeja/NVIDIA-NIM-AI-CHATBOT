import os
from openai import OpenAI

# Read the NVIDIA API key from the environment variable
api_key = os.getenv("NVIDIA_NIM_API_KEY")

if not api_key:
    print("ERROR: NVIDIA_NIM_API_KEY is not set.")
    print("Set the environment variable and try again.")
    exit()

# Create the NVIDIA NIM client
client = OpenAI(
    api_key=api_key,
    base_url="https://integrate.api.nvidia.com/v1"
)

print("=" * 60)
print("        NVIDIA NIM AI CHATBOT")
print("=" * 60)
print("Type 'exit' to quit.")
print()

# Store conversation history
messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nGoodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    try:
        response = client.chat.completions.create(
            model="meta/llama-3.1-8b-instruct",
            messages=messages,
            temperature=0.7,
            max_tokens=1024,
        )

        assistant_reply = response.choices[0].message.content

        print("\nAI:")
        print(assistant_reply)
        print()

        messages.append(
            {
                "role": "assistant",
                "content": assistant_reply
            }
        )

    except Exception as e:
        print("\nError:")
        print(e)