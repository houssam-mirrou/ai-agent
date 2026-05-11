import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompt import system_prompt
from functions.call_function import available_functions, call_function


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    model_name = "gemini-2.5-flash"

    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    for _ in range(20):
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=config
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.function_calls:
            function_responses = []

            for function_call in response.function_calls:
                result = call_function(function_call, args.verbose)

                tool_response = result.parts[0].function_response.response

                if args.verbose:
                    print(f"-> {tool_response}")

                function_responses.append(result.parts[0])

            messages.append(
                types.Content(role="user", parts=function_responses)
            )

            continue
        print("Final response:")
        print(response.text)
        return

    print("Error: model did not finish in 20 iterations")
    exit(1)


if __name__ == "__main__":
    main()