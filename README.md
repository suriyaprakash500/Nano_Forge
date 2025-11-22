# NanoForge

**Turn your problems into disposable, single-file utilities.**

**NanoForge** is a web application that uses AI to generate ephemeral, self-contained HTML tools based on natural language prompts. Describe your specific need (e.g., "A bill splitter for 7 people"), and get a fully functional tool that you can download and keep forever.

## Features

-   **AI-Powered Generation**: Uses Google's Gemini API (`gemini-flash-latest`) to create custom tools.
-   **Single-File Output**: Generated tools are self-contained HTML files with embedded CSS and JS. No external dependencies required to run them.
-   **Modern UI**: A sleek, dark-mode interface with glassmorphism effects and animated backgrounds.
-   **Instant Preview**: Preview your generated tool directly in the browser before downloading.

## Prerequisites

-   Python 3.9+
-   A Google Gemini API Key (Get one from [Google AI Studio](https://aistudio.google.com/))

## Installation

1.  **Clone the repository** (or download the source):
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Environment Variables**:
    -   Create a `.env` file in the root directory.
    -   Add your Gemini API key:
        ```env
        GEMINI_API_KEY=your_api_key_here
        ```

## Usage

1.  **Start the Flask server**:
    ```bash
    python app.py
    ```

2.  **Open the application**:
    Navigate to `http://127.0.0.1:5000` in your web browser.

3.  **Generate a Tool**:
    -   Enter a description of the tool you need in the text area.
    -   Click **Generate Tool**.
    -   Wait for the magic to happen!
    -   Preview or Download your new micro-tool.

## Project Structure

-   `app.py`: Flask application entry point.
-   `utils/generator.py`: Logic for interacting with the Gemini API.
-   `templates/index.html`: Main application interface.
-   `static/style.css`: Modern styling with glassmorphism.
-   `requirements.txt`: Python dependencies.

## License

[MIT License](LICENSE)
