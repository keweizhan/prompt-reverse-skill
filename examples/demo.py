import json
from core.pipeline import run_pipeline
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    path = input("Enter image path: ")

    result = run_pipeline(path)

    print("\n--- TYPE ---")
    print(result["type"])

    print("\n--- STRUCTURED DATA ---")
    print(json.dumps(result["structured_data"], indent=2))

    print("\n--- PROMPT ---")
    print(json.dumps(result["prompts"], indent=2))