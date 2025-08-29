# Gemini CLI

This script provides a command-line interface to generate text and images using the Google Gemini API.

## Features

- Generate text from a prompt.
- Generate images from a prompt.

## Prerequisites

- Python 3
- An API key for the Gemini API.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/gemini-cli.git
    cd gemini-cli
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the required dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set your Gemini API key as an environment variable:**

    ```bash
    export GEMINI_API_KEY="YOUR_API_KEY"
    ```

## Usage

The script has two modes: `text` and `image`.

### Text Generation

To generate text, use the `text` mode followed by your prompt:

```bash
python main.py text "Your text prompt here"
```

### Image Generation

To generate images, use the `image` mode followed by your prompt. This will generate three images and save them to your Downloads folder.

```bash
python main.py image "Your image prompt here"
```

## Example

```bash
# Generate text
python main.py text "Write a short story about a robot who discovers music."

# Generate images
python main.py image "A futuristic cityscape at sunset."
```
