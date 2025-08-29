import os
import argparse
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

def generate_text(prompt: str):
    """Generates text using the Gemini API."""
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )

    print(response.text)

def generate_image(prompt: str):
    """Generates three images using the Gemini API and saves them to the Downloads folder."""
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    downloads_folder = os.path.expanduser('~/Downloads')

    for i in range(3):
        response = client.models.generate_content(
            model="gemini-2.0-flash-preview-image-generation",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=['TEXT', 'IMAGE']
            )
        )

        for part in response.candidates[0].content.parts:
            if part.text is not None:
                print(part.text)
            elif part.inline_data is not None:
                image = Image.open(BytesIO(part.inline_data.data))
                image_path = os.path.join(downloads_folder, f"gemini-native-image-{i+1}.png")
                image.save(image_path)
                print(f"Image saved to {image_path}")
                image.show()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate text or images using the Gemini API.")
    parser.add_argument("mode", choices=["text", "image"], help="The mode to run in.")
    parser.add_argument("prompt", help="The prompt to use for generation.")
    args = parser.parse_args()

    if args.mode == "text":
        generate_text(args.prompt)
    elif args.mode == "image":
        generate_image(args.prompt)
