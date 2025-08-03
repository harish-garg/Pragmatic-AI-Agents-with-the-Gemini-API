import os
import json
from google import genai

# --- The Tool: A Mock Web Search Function ---
def web_search(query: str) -> str:
    """Performs a web search for a given query and returns the top results as a JSON string."""
    print(f"[Tool Called] web_search(query='{query}')")
    # For this book, we simulate the search to ensure consistent results.
    # In a real-world application, this would call a live search API (e.g., Google Search API).
    if "latest version of the Django web framework" in query.lower():
        return json.dumps({
            "results": [
                {
                    "title": "Django 5.2 Release Notes",
                    "snippet": "Django 5.2 introduces asynchronous model methods (`asave()`, `adelete()`), improved database performance monitoring...",
                    "url": "https://docs.djangoproject.com/en/5.2/releases/5.2/"
                }
            ]
        })
    else:
        return json.dumps({"results": []})

# --- Main Agent Logic ---
def main():
    # --- Setup (same as before) ---
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    client = genai.Client(api_key=api_key)

    # --- Make the Model Aware of the Tool ---
    model = client.generative_model(
        model="gemini-1.5-flash",
        tools=[web_search]
    )
    chat = model.start_chat()

    # --- The User's Prompt (a question the model can't know) ---
    prompt = "What were the key features announced for the latest version of the Django web framework?"
    print(f"User: {prompt}")

    # --- The "Think, Act, Observe" Loop ---
    response = chat.send_message(prompt)

    if response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        
        # Act: Execute the function call
        function_response = web_search(query=function_call.args["query"])

        # Observe: Send the result back to the model
        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name="web_search",
                response={"result": function_response}
            ))
        )

    # --- Print the Final, Grounded Answer ---
    print(f"Agent: {response.text}")

if __name__ == "__main__":
    main()
