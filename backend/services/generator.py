# backend/services/generator.py

LENGTH_MAP = {
    "short": 2,
    "medium": 3,
    "long": 4
}

TONE_MAP = {
    "casual": {
        "intro": "Hey guys! Today we're talking about {topic}.",
        "point": "Here's something to keep in mind: {point}",
        "outro": "That's it for now—don't forget to like and subscribe!"
    },
    "professional": {
        "intro": "Welcome back. In today's video, we'll discuss {topic}.",
        "point": "One important aspect is {point}.",
        "outro": "Thank you for watching. Please like and subscribe for more insights."
    },
    "funny": {
        "intro": "What's up legends! Today's hot topic is {topic}.",
        "point": "Okay, here's a spicy tip: {point}",
        "outro": "That's all, folks—smash that like button harder than your morning alarm!"
    }
}

DUMMY_POINTS = [
    "Stay consistent with your routine.",
    "Avoid distractions as much as possible.",
    "Take regular breaks to stay fresh.",
    "Track your progress and adjust when needed."
]

def generate_script(topic: str, length: str = "medium", tone: str = "casual") -> str:
    """Generate a simple script based on topic, length, and tone."""

    # Defaults
    num_points = LENGTH_MAP.get(length, 3)
    tone_style = TONE_MAP.get(tone, TONE_MAP["casual"])

    # Build sections
    script = []
    script.append(tone_style["intro"].format(topic=topic))

    for i in range(num_points):
        point = DUMMY_POINTS[i % len(DUMMY_POINTS)]
        script.append(tone_style["point"].format(point=point))

    script.append(tone_style["outro"])

    return " ".join(script)
