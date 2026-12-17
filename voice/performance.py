"""Convert timed story beats to voice cues without loading a speech model."""


def plan(cues):
    if isinstance(cues, dict):
        fps = cues.get("fps", 30)
        mapping = [
            "question",
            "story",
            "tense",
            "low",
            "setup",
            "shock",
            "tense",
            "story",
            "reveal",
            "warm",
        ]
        genre = str(cues.get("genre", "")).lower()
        if "horror" in genre:
            mapping = [
                "dread",
                "memory",
                "tense",
                "hush",
                "setup",
                "panic",
                "dread",
                "stunned",
                "grief",
                "relief",
            ]
        elif "mystery" in genre:
            mapping = [
                "question",
                "story",
                "setup",
                "low",
                "tense",
                "shock",
                "story",
                "hush",
                "reveal",
                "warm",
            ]
        cues = [
            [
                b["first"] / fps + 0.035,
                b["endExclusive"] / fps - 0.06,
                b["line"],
                b.get("mood", m),
            ]
            for b, m in zip(cues["beats"], mapping, strict=True)
        ]
    return cues
