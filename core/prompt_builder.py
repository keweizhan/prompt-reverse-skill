from core.templates import *

def build_negative_prompt(type_: str) -> str:
    """
    Generate negative prompt based on content type.
    """

    base = [
        "low quality",
        "worst quality",
        "blurry",
        "out of focus",
        "noise",
        "grainy",
        "distorted",
        "artifact",
        "jpeg artifacts",
        "watermark",
        "text",
        "logo"
    ]

    # photography
    if type_ == "photography":
        base += [
            "cartoon",
            "anime",
            "illustration",
            "3d render",
            "cgi",
            "fake",
            "unrealistic"
        ]

    return ", ".join(base)

def normalize_subject(subject: str) -> str:
    """
    Fix singular/plural issues.
    """
    subject = subject.strip().lower()

    if subject.endswith("s"):
        return f"a cluster of {subject}"
    return f"a {subject}"


def clean_details(details: str) -> str:
    """
    Clean unnatural phrasing like 'includes ...'
    """
    details = details.lower().strip()

    if details.startswith("includes"):
        details = details.replace("includes", "").strip()

    return details


def clean_composition(comp: str) -> str:
    """
    Remove machine-like prefix.
    """
    return comp.replace("composition:", "").strip()


def build_description(data: dict) -> str:
    subject = normalize_subject(data["subject"])

    has_text = "text" in data["details"].lower()

    if has_text:
        extra = "with stylized text overlay"
    else:
        extra = f"with {clean_details(data['details'])}"

    return f"""
{subject} {extra},
clean composition, centered layout,
in {data['style']} style,
shot with {data['lighting']} lighting,
featuring {data['color']} tones,
high detail, realistic texture
""".strip()


def build_style_prompt(data: dict, type_: str) -> str:
    """
    Apply domain-specific style templates.
    """

    desc = build_description(data)

    if type_ == "photography":
        return PHOTO_TEMPLATE.format(desc=desc)

    elif type_ == "illustration":
        return ILLUSTRATION_TEMPLATE.format(desc=desc)

    elif type_ == "3d":
        return THREED_TEMPLATE.format(desc=desc)

    elif type_ == "typography":
        return TYPOGRAPHY_TEMPLATE.format(desc=desc)

    elif type_ == "landscape":
        return LANDSCAPE_TEMPLATE.format(desc=desc)

    elif type_ == "character":
        return CHARACTER_TEMPLATE.format(desc=desc)

    else:
        return GENERAL_TEMPLATE.format(desc=desc)


def build_prompts(data: dict, type_: str) -> dict:
    base_prompt = build_style_prompt(data, type_)
    negative_prompt = build_negative_prompt(type_)

    return {
        "stable_diffusion": {
            "positive": f"{base_prompt}, (best quality:1.2), ultra detailed, 8k, sharp focus",
            "negative": negative_prompt
        },

        "midjourney": f"{base_prompt} --v 6 --ar 1:1 --style raw --q 2 --no {negative_prompt}",

        "dalle": f"{base_prompt}, highly detailed, realistic lighting"
    }