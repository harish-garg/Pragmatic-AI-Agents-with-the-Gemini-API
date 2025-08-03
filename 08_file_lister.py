import os
import json
from google import genai

# --- The Tool: A function to list files ---
# WARNING: This function gives the AI model access to your filesystem.
# This is a potential security risk. In a real-world application,
# you must sandbox this and carefully restrict which paths can be accessed.
def list_directory(path: str = ".") -> str:
    """Lists the files and directories at a given path."""
    print(f"[Tool Called] list_directory(path='{path}')")
    try:
        entries = os.listdir(path)
        return json.dumps({"status": "success", "contents": entries})
    except FileNotFoundError:
        return json.dumps({"status": "error", "message": "Directory not found."})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

# --- Main Agent Logic ---
def main():
    # --- Setup ---
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    client = genai.Client(api_key=api_key)
    model = client.generative_model(model="gemini-1.5-flash", tools=[list_directory])
    chat = model.start_chat()

    # --- The User's Prompt ---
    prompt = "What files are in the current project directory?"
    print(f"User: {prompt}")

    # --- The "Think, Act, Observe" Loop ---
    response = chat.send_message(prompt)

    if response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        
        if function_call.name == "list_directory":
            # Act: Execute the local function
            function_response = list_directory(path=function_call.args.get("path", "."))

            # Observe: Send the result back to the model
            response = chat.send_message(
                part=genai.Part(function_response=genai.FunctionResponse(
                    name="list_directory",
                    response={"result": function_response}
                ))
            )

    # --- Print the Final Answer ---
    print(f"Agent: {response.text}")

if __name__ == "__main__":
    main()
