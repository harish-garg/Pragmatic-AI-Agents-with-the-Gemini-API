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
            content = f.read()
        return json.dumps({"status": "success", "content": content})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

# --- Main Agent Logic ---
def run_agent(prompt: str):
    print(f"\n--- Running Code Reader for: \"{prompt}\" ---")
    
    # --- Setup ---
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model = client.generative_model(
        model="gemini-1.5-flash",
        tools=[list_directory, read_file]
    )
    chat = model.start_chat()

    # --- The Loop ---
    response = chat.send_message(prompt)
    while response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        tool_name = function_call.name
        tool_args = function_call.args

        print(f"Agent wants to call tool: {tool_name} with args: {tool_args}")

        # Act: Execute the correct tool
        if tool_name == "list_directory":
            function_response = list_directory(**tool_args)
        elif tool_name == "read_file":
            function_response = read_file(**tool_args)
        else:
            raise ValueError(f"Unknown tool: {tool_name}")

        # Observe: Send the result back to the model
        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name=tool_name,
                response={"result": function_response}
            ))
        )

    # --- Print Final Answer ---
    print(f"Agent: {response.text}")

# --- Run the Agent ---
if __name__ == "__main__":
    run_agent("Can you read the `04_weather_bot.py` file and tell me what it does?")
