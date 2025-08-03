import os
import json
from google import genai

# --- Filesystem Tools ---
# WARNING: These functions grant the AI model access to your filesystem.
# Ensure this is run in a sandboxed environment in a real application.

def list_directory(path: str = ".") -> str:
    """Lists the files and directories at a given path."""
    print(f"[Tool Called] list_directory(path='{path}')")
    try:
        return json.dumps({"status": "success", "contents": os.listdir(path)})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

def read_file(file_path: str) -> str:
    """Reads the content of a specified file."""
    print(f"[Tool Called] read_file(file_path='{file_path}')")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.dumps({"status": "success", "content": f.read()})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

def search_file_content(pattern: str, directory: str = ".") -> str:
    """Searches for a regex pattern in all files in a directory."""
    print(f"[Tool Called] search_file_content(pattern='{pattern}', directory='{directory}')")
    results = []
    try:
        for root, _, files in os.walk(directory):
            for name in files:
                file_path = os.path.join(root, name)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        if pattern in f.read():
                            results.append(file_path)
                except Exception:
                    continue # Ignore files that can't be read
        return json.dumps({"status": "success", "found_in": results})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

# --- Main Agent Logic ---
def main():
    # --- Setup ---
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model = client.generative_model(
        model="gemini-1.5-flash",
        tools=[list_directory, read_file, search_file_content]
    )
    chat = model.start_chat()
    print("--- Codebase Assistant Initialized ---")
    print("Ask me questions about the codebase. Type 'exit' to quit.")

    # --- Interactive Chat Loop ---
    while True:
        prompt = input("You: ")
        if prompt.lower() == 'exit':
            break

        response = chat.send_message(prompt)

        # The multi-step tool-use loop
        while response.candidates[0].content.parts[0].function_call:
            function_call = response.candidates[0].content.parts[0].function_call
            tool_name = function_call.name
            tool_args = function_call.args
            print(f"Agent wants to call tool: {tool_name} with args: {tool_args}")

            if tool_name == "list_directory":
                function_response = list_directory(**tool_args)
            elif tool_name == "read_file":
                function_response = read_file(**tool_args)
            elif tool_name == "search_file_content":
                function_response = search_file_content(**tool_args)
            else:
                raise ValueError(f"Unknown tool: {tool_name}")

            response = chat.send_message(
                part=genai.Part(function_response=genai.FunctionResponse(
                    name=tool_name,
                    response={"result": function_response}
                ))
            )

        print(f"Agent: {response.text}")

if __name__ == "__main__":
    main()
