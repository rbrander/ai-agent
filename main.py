import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERATIONS, model_name

def main():
  print("Hello from ai-agent!")

  # Environment variables
  load_dotenv()
  api_key = os.environ.get("GEMINI_API_KEY")
  if api_key == None:
    raise Exception("missing API key")

  # Argument Parsing
  parser = argparse.ArgumentParser(description="Chatbot")
  parser.add_argument("user_prompt", type=str, help="User prompt")
  parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
  args = parser.parse_args()

  # State
  client = genai.Client(api_key=api_key)
  messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
  function_results = []

  success = False
  for _ in range(MAX_ITERATIONS):
    # API Query
    response = client.models.generate_content(
      model=model_name,
      contents=messages,
      config=types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=0,
        tools=[available_functions]
      )
    )
    if response.usage_metadata == None:
      raise RuntimeError("API request failed; missing usage metadata in response!")
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    if response.candidates != None:
      for candidate in response.candidates:
        messages.append(candidate.content)

    # Output
    if args.verbose:
      print(f"User prompt: {args.user_prompt}")
      print(f"Prompt tokens: {prompt_tokens}")
      print(f"Response tokens: {response_tokens}")
    if response.function_calls != None:
      for function_call in response.function_calls:
        function_call_result = call_function(function_call, args.verbose)
        if function_call_result.parts == None or len(function_call_result.parts) == 0:
          raise Exception("Missing parts")
        if function_call_result.parts[0].function_response == None:
          raise Exception("Missing function response")
        function_response = function_call_result.parts[0].function_response.response
        if function_response == None:
          raise Exception("Missing function response")
        function_results.append(function_call_result.parts[0])
        if args.verbose:
          print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_results))
    else:
      success = True
      print(response.text)
      break;
  if not success:
    print('Max iterations exceeded')
    exit(1)


if __name__ == "__main__":
  main()
