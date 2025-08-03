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
# Make sure you have an image file named 'cat.jpg' in the same directory.
# The reader should be instructed to replace the placeholder with a real image.
print("Loading image: cat.jpg")
try:
    img = Image.open("cat.jpg")
except FileNotFoundError:
    print("Error: cat.jpg not found. Please make sure the image file is in the same directory.")
    exit()

# --- Generate Content from Image and Text ---
# The vision model can take both text and images as input.
# We are asking it to describe the image.
print("Asking Gemini to describe the image...")
response = client.models.generate_content(
    model='gemini-1.5-flash',
    contents=["Describe this image in detail.", img]
)

# --- Print the Answer ---
print("\n--- Gemini's Description ---")
print(response.text)
print("---------------------------")
