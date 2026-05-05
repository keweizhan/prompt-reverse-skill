def classify(data: dict) -> str:
    text = " ".join(str(v) for v in data.values()).lower()

    if "3d" in text or "render" in text:
        return "3d"
    elif "photo" in text or "camera" in text:
        return "photography"
    elif "illustration" in text or "anime" in text:
        return "illustration"
    elif "logo" in text or "font" in text:
        return "typography"
    elif "landscape" in text:
        return "landscape"
    elif "character" in text or "person" in text:
        return "character"
    else:
        return "general"