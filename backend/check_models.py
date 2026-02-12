import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("=" * 60)
print("Available Google Gemini Models:")
print("=" * 60)

for model in genai.list_models():
    if 'embed' in model.name.lower():
        print(f"\n✅ EMBEDDING MODEL FOUND:")
        print(f"   Name: {model.name}")
        print(f"   Display Name: {model.display_name}")
        print(f"   Supported Methods: {model.supported_generation_methods}")