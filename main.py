import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

cli_args = sys.argv
user_prompt = ""

if len(cli_args) <= 3:
    def main():
        for args in cli_args:
            if args != "--verbose":
                user_prompt = args

        messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model='gemini-2.0-flash-001', contents=messages
        )
        if "--verbose" in cli_args:
            print(f"User prompt: {response.text}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        else:
            print(response.text)

    if __name__ == "__main__":
        main()

else:
    print("Invalid command line arguments!")
    sys.exit(1)