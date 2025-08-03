import os
import json
from google import genai

# --- The Tool: A Mock Web Search Function (with more data) ---
def web_search(query: str) -> str:
    """Performs a web search for a given query and returns the top results as a JSON string."""
    print(f"[Tool Called] web_search(query='{query}')")
    # Mocked results for a multi-step query
    if "fastapi" in query.lower() and "pros and cons" in query.lower():
        return json.dumps({
            "results": [
                {"title": "FastAPI vs Django", "snippet": "FastAPI is known for its high performance and is great for building APIs. Pros: Speed, automatic docs. Cons: Smaller community.", "url": "..."}
            ]
        })
    elif "django" in query.lower() and "pros and cons" in query.lower():
        return json.dumps({
            "results": [
                {"title": "Django vs FastAPI", "snippet": "Django is a full-featured framework. Pros: Batteries-included, strong ORM. Cons: Can be slower, more monolithic.", "url": "..."}
            ]
        })
    else:
        return json.dumps({"results": []})

# --- Main Agent Logic (with a loop) ---
def run_agent(prompt: str):
    print(f"\n--- Running Market Researcher for: \"{prompt}\" ---")
    
    # --- Setup ---
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    client = genai.Client(api_key=api_key)
    model = client.generative_model(model="gemini-1.5-flash", tools=[web_search])
    chat = model.start_chat()

    # --- Initial Prompt ---
    response = chat.send_message(prompt)

    # --- The Loop ---
    # Keep running the loop until the model has a final text response.
    while response.candidates[0].content.parts[0].function_call:
        print("Agent needs to use a tool...")
        function_call = response.candidates[0].content.parts[0].function_call
        
        # Act: Execute the function call
        function_response = web_search(query=function_call.args["query"])

        # Observe: Send the result back to the model
        print("Sending tool output back to the agent...")
        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name="web_search",
                response={"result": function_response}
            ))
        )

    # --- Print the Final, Synthesized Answer ---
    print(f"\n--- Agent's Final Analysis ---")
    print(response.text)
    print("-----------------------------")

# --- Run the Agent ---
if __name__ == "__main__":
    run_agent("Compare the pros and cons of using FastAPI vs. Django for a new project.")
