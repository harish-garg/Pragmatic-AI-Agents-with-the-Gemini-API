import os
from google import genai

# --- Get the API Key ---
# This script looks for an environment variable named GEMINI_API_KEY.
# You can set this in your terminal before running the script,
# or replace `os.environ.get("GEMINI_API_KEY")` with your actual key string.
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set.")

# --- Initialize the Client ---
# Create a client instance using the API key.
client = genai.Client(api_key=api_key)

# --- Ask a Question ---
# Use the client to generate content from the model.
# We are using 'gemini-1.5-flash', which is a fast and versatile model.
print("Asking Gemini: Why is the sky blue?")
response = client.models.generate_content(
    model='gemini-1.5-flash',
    contents='Why is the sky blue?'
)

# --- Print the Answer ---
# The response object contains the model's answer in the 'text' attribute.
print("\n--- Gemini's Answer ---")
print(response.text)
print("-----------------------")
