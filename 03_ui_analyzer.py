import os
from google import genai
from PIL import Image

# --- Get the API Key ---
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set.")

# --- Initialize the Client ---
client = genai.Client(api_key=api_key)

# --- Load the Image ---
# Make sure you have an image file named 'ui_screenshot.png' in the same directory.
print("Loading UI screenshot: ui_screenshot.png")
try:
    img = Image.open("ui_screenshot.png")
except FileNotFoundError:
    print("Error: ui_screenshot.png not found. Please make sure the image file is in the same directory.")
    exit()

# --- The Prompt for the Agent ---
# This is a more sophisticated prompt designed to elicit specific feedback.
# It sets a persona (UX designer) and asks for actionable suggestions.
prompt = """
You are an expert UX/UI designer. 
Analyze the following screenshot of a web application. 
Provide a detailed analysis covering these areas:
1.  **First Impressions:** What is your initial reaction to the design?
2.  **Clarity & Readability:** Is the text easy to read? Is the layout intuitive?
3.  **Visual Hierarchy:** Does the design guide the user's attention to the most important elements?
4.  **Actionable Suggestions:** Provide 3 specific, actionable suggestions for improvement. For each suggestion, explain why it would improve the user experience.
"""

# --- Generate Content from Image and Text ---
print("Asking Gemini for UI/UX feedback...")
response = client.models.generate_content(
    model='gemini-1.5-flash',
    contents=[prompt, img]
)

# --- Print the Answer ---
print("\n--- Gemini's UI/UX Analysis ---")
print(response.text)
print("--------------------------------")
