from openai import OpenAI
import base64
import os
import json

def get_client():
    return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_image(image_path):
    """
    Convert image to structured JSON description.
    """

    client = get_client()

    with open(image_path, "rb") as f:
        img = base64.b64encode(f.read()).decode()

    prompt = """
    Analyze this image and return ONLY valid JSON.

    STRICT JSON FORMAT:
    {
        "subject": "",
        "style": "",
        "lighting": "",
        "color": "",
        "composition": "",
        "details": ""
    }

    Rules:
    - No markdown
    - No explanation
    - No extra fields
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{img}"
                        }
                    }
                ]
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content.strip()

    # clean markdown
    if content.startswith("```"):
        lines = content.split("\n")
        content = "\n".join(lines[1:-1])

    # parse JSON
    for attempt in range(2):
        try:
            return json.loads(content)
        except Exception as e:
            print(f"[Attempt {attempt+1}] JSON parse failed:", e)

    # fallback
    return {
        "subject": content[:200],
        "style": "",
        "lighting": "",
        "color": "",
        "composition": "",
        "details": ""
    }