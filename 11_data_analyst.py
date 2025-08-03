import os
import io
import sys
import json
from contextlib import redirect_stdout
from google import genai

# --- The Most Powerful Tool: A Code Interpreter ---
#
# CRITICAL SECURITY WARNING:
# This function executes AI-generated code. This is EXTREMELY DANGEROUS.
# An LLM could generate malicious code that deletes your files, steals your data,
# or installs malware. 
#
# DO NOT RUN THIS IN A REAL-WORLD APPLICATION WITHOUT A SECURE SANDBOX.
# A sandbox is an isolated environment (like a Docker container with no network access
# and restricted file permissions) that prevents the code from harming your system.
# For this educational example, we are proceeding with caution.
#
def execute_python_code(code: str) -> str:
    """Executes a string of Python code and returns its output."""
    print(f"[!!! DANGER !!!] Executing AI-generated code:\n---\n{code}\n---")
    
    # Capture the output of the executed code
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        try:
            # Execute the code
            exec(code, globals())
            output = buffer.getvalue()
            status = "success"
        except Exception as e:
            output = str(e)
            status = "error"

    return json.dumps({"status": status, "output": output})

# --- Main Agent Logic ---
def main():
    # --- Setup ---
    # We need to make sure pandas is installed for the agent's code to work.
    try:
        import pandas as pd
    except ImportError:
        print("Pandas library not found. Please run 'pip install pandas'")
        return

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    # We also give it the list_directory tool to help it find the file.
    model = client.generative_model(model="gemini-1.5-flash", tools=[execute_python_code, list_directory])
    chat = model.start_chat()

    # --- The User's Prompt ---
    prompt = "Based on the sales_data.csv file, what was our total revenue, and which product was the top seller by units sold?"
    print(f"User: {prompt}")

    # --- The Loop ---
    response = chat.send_message(prompt)
    while response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        tool_name = function_call.name
        tool_args = function_call.args

        if tool_name == "execute_python_code":
            function_response = execute_python_code(code=tool_args["code"])
        elif tool_name == "list_directory":
            function_response = list_directory()
        else:
            raise ValueError(f"Unknown tool: {tool_name}")

        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name=tool_name,
                response={"result": function_response}
            ))
        )

    # --- Print Final Answer ---
    print(f"Agent: {response.text}")

if __name__ == "__main__":
    main()
