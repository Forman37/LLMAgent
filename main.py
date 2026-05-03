import os
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Promp")
    parser.add_argument("user_prompt", type=str, help="Please type a prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    function_responses = []
    for _ in range(20):
        response, function_result = generate_content(client, messages, args)

        if response.text is not None:
            print(f"Final Response: {response.text}")
            return

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_responses.append(function_result)

        messages.append(types.Content(role="user", parts=function_responses))

    print("Maximum iterations reached")
    return 1


def generate_content(client, messages, args):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        if response.usage_metadata is not None:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    function_result = None
    if response.function_calls is not None:
        for call in response.function_calls:
            function_call_result = call_function(call, args.verbose)

            if function_call_result.parts is None:
                raise Exception("Parts is empty")

            if function_call_result.parts[0].function_response is None:
                raise Exception("Function response None in parts")

            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function response is None")

            function_result = function_call_result.parts[0]

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    return response, function_result


if __name__ == "__main__":
    main()
