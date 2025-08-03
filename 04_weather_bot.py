import os
from google import genai

# --- The Tool: A Simple Python Function ---
def get_weather(location: str) -> str:
    """Gets the current weather for a specified location."""
    # In a real app, this would call a weather API.
    # For this example, we'll use a mock response for simplicity.
    print(f"[Tool Called] get_weather(location='{location}')")
    if "london" in location.lower():
        return "It's currently 15°C and cloudy in London."
    elif "tokyo" in location.lower():
        return "It's 28°C and sunny in Tokyo."
    elif "paris" in location.lower():
        return "It's 18°C with a chance of rain in Paris."
    else:
        return "Sorry, I don't have the weather for that location."

# --- Main Agent Logic ---
def main():
    # --- Get the API Key ---
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")

    # --- Initialize the Client ---
    client = genai.Client(api_key=api_key)

    # --- Make the Model Aware of the Tool ---
    # The model is now aware of the `get_weather` function.
    model = client.generative_model(
        model="gemini-1.5-flash",
        tools=[get_weather] # Pass the function directly
    )

    # --- Start a Chat Session ---
    # We use a chat session to maintain context over multiple turns.
    chat = model.start_chat()

    # --- The User's Prompt ---
    prompt = "What is the weather like in London?"
    print(f"User: {prompt}")

    # --- First API Call (Model decides to use the tool) ---
    response = chat.send_message(prompt)
    
    # --- Check for a Function Call ---
    # The model returns a function call request instead of a text response.
    if response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        
        # --- Execute the Function ---
        # We call the actual Python function with the arguments provided by the model.
        function_response = get_weather(location=function_call.args["location"])

        # --- Second API Call (Send the function's result back to the model) ---
        # The model uses the weather information to generate a natural language response.
        response = chat.send_message(
            part=genai.Part(function_response=genai.FunctionResponse(
                name="get_weather",
                response={"result": function_response}
            ))
        )

    # --- Print the Final Answer ---
    print(f"Agent: {response.text}")

if __name__ == "__main__":
    main()
