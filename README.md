# Code Examples for "Pragmatic AI Agents with the Gemini API"

**GitHub Repository:** [https://github.com/harish-garg/Pragmatic-AI-Agents-with-the-Gemini-API](https://github.com/harish-garg/Pragmatic-AI-Agents-with-the-Gemini-API)

This directory contains all the Python code examples for the book. Each script is numbered to correspond with its appearance in the chapters and demonstrates a specific concept in building AI agents with the Google Gemini API.

## 1. Setup Instructions

To run these examples, you will need Python 3.8+ and the libraries listed in the `requirements.txt` file.

### Step A: Set Up a Virtual Environment (Recommended)

It is highly recommended to use a Python virtual environment to avoid conflicts with other projects. Navigate to this `book_examples` directory in your terminal and run:

```bash
# Create a virtual environment named 'venv'
python -m venv venv

# Activate the environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step B: Install Dependencies

With your virtual environment active, install all the necessary libraries using pip:

```bash
pip install -r requirements.txt
```

### Step C: Set Your API Key

These examples require a Google Gemini API key. 

1.  Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey).
2.  Set it as an environment variable named `GEMINI_API_KEY`. The scripts will read this variable automatically.

    ```bash
    # On Windows (Command Prompt)
    set GEMINI_API_KEY="YOUR_API_KEY_HERE"

    # On Windows (PowerShell)
    $env:GEMINI_API_KEY="YOUR_API_KEY_HERE"

    # On macOS/Linux
    export GEMINI_API_KEY="YOUR_API_KEY_HERE"
    ```

## 2. Running the Examples

Make sure your virtual environment is active and your API key is set before running any script.

*   **01_hello_gemini.py**: Your first API call.
    ```bash
    python 01_hello_gemini.py
    ```

*   **02_image_description.py**: Describes an image. **Note:** Replace the placeholder `cat.jpg` with a real JPG image first.
    ```bash
    python 02_image_description.py
    ```

*   **03_ui_analyzer.py**: Analyzes a UI screenshot. **Note:** Replace the placeholder `ui_screenshot.png` with a real PNG image first.
    ```bash
    python 03_ui_analyzer.py
    ```

*   **04_weather_bot.py**: A simple, single-tool agent.
    ```bash
    python 04_weather_bot.py
    ```

*   **05_personal_assistant.py**: An agent that chooses between multiple tools.
    ```bash
    python 05_personal_assistant.py
    ```

*   **06_fact_checker.py**: An agent that uses web search to answer questions about recent events.
    ```bash
    python 06_fact_checker.py
    ```

*   **07_market_researcher.py**: An agent that performs multiple searches to write a comparison.
    ```bash
    python 07_market_researcher.py
    ```

*   **08_file_lister.py**: An agent that can list files in the project directory.
    ```bash
    python 08_file_lister.py
    ```

*   **09_code_reader.py**: An agent that can read the contents of a file to answer questions.
    ```bash
    python 09_code_reader.py
    ```

*   **10_codebase_assistant.py**: A fully interactive CLI assistant for asking questions about the codebase. Run the script, then type your questions at the prompt.
    ```bash
    python 10_codebase_assistant.py
    ```

*   **11_data_analyst.py**: The most advanced agent, which writes and executes its own Python code to analyze a CSV file. **CRITICAL:** This script is for educational purposes and demonstrates a dangerous pattern. Read the security warnings in Chapter 7 before running.
    ```bash
    python 11_data_analyst.py
    ```

