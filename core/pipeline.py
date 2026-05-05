from core.prompt_builder import build_prompts
from core.analyzer import analyze_image
from core.classifier import classify

def run_pipeline(image_path):
    data = analyze_image(image_path)
    type_ = classify(data)

    prompts = build_prompts(data, type_)

    return {
        "type": type_,
        "structured_data": data,
        "prompts": prompts
    }