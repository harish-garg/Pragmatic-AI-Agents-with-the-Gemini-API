import os
import json
from google import genai

# --- The Tools: Mock Functions for a Personal Assistant ---

def send_email(to: str, subject: str, body: str) -> str:
    """Sends an email to a specified recipient."""
    print(f"[Tool Called] send_email(to='{to}', subject='{subject}')")
    # Mock implementation: In a real app, this would use an email API.
    return json.dumps({"status": "success", "message": f"Email sent to {to}"})

def add_calendar_event(title: str, date: str, time: str) -> str:
    """Adds an event to the user's calendar."""
    print(f"[Tool Called] add_calendar_event(title='{title}', date='{date}', time='{time}')")
    # Mock implementation: In a real app, this would use a calendar API.
    return json.dumps({"status": "success", "event_id": "evt_12345"})

# --- Main Agent Logic ---
def run_agent(prompt: str):
    print(f"\n--- Running Agent for Prompt: \"{prompt}\" ---")
    
    # --- Get the API Key & Initialize Client (same as before) ---
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    client = genai.Client(api_key=api_key)

    # --- Make the Model Aware of MULTIPLE Tools ---
    model = client.generative_model(
        model="gemini-1.5-flash",
        tools=[send_email, add_calendar_event] # Pass a list of functions
    )

    chat = model.start_chat()
    response = chat.send_message(prompt)

    # --- Check for a Function Call ---
    if response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        tool_name = function_call.name
        tool_args = function_call.args

        # --- Execute the Correct Tool ---
        if tool_name == "send_email":
            function_response = send_email(
                to=tool_args["to"],
                subject=tool_args["subject"],
                body=tool_args["body"]
            )
        elif tool_name == "add_calendar_event":
            function_response = add_calendar_event(
                title=tool_args["title"],
                date=tool_args["date"],
                time=tool_args["time"]
            )
        else:
            raise ValueError(f"Unknown tool: {tool_name}")

        # --- Send the result back to the model ---
        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name=tool_name,
                response={"result": function_response}
            ))
        )

    print(f"Agent: {response.text}")

# --- Run with Different Prompts ---
if __name__ == "__main__":
    run_agent("Email Jane at jane@example.com to confirm our meeting for tomorrow at 10am.")
    run_agent("Please schedule a 'Project Phoenix Sync' for this Friday at 3:00 PM.")
    run_agent("what is the weather in Paris?") # Example of a prompt that doesn't use a tool
