"""Check a LinkedIn caption against house rules before it is published.

Usage:
  python3 check_post.py post.txt --image-text "Headline on the image"
"""
import argparse
import re
import sys

COMMON = set("a an and are as at be both but by for from has have in is it its of on one or that the their this to was were with".split())
NUMBER_WORDS = set("two three four five six seven eight nine ten half double twice million billion".split())
MAX_HASHTAGS = 1
OVERLAP_LIMIT = 0.6


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - COMMON


def overlap(a, b):
    """Share of the shorter text's meaningful words that also appear in the other."""
    a, b = words(a), words(b)
    return len(a & b) / min(len(a), len(b)) if a and b else 0.0


def check(post, image_text=""):
    problems = []
    lines = [line.strip() for line in post.splitlines() if line.strip()]
    if not lines:
        return ["The post is empty."]
    hook = " ".join(lines[:2])
    if "\u2014" in post:
        problems.append("Contains an em dash.")
    if re.search(r"https?://|www\.", post):
        problems.append("Contains a link. House rule: no links in the caption.")
    if len(re.findall(r"(?<!\w)#\w+", post)) > MAX_HASHTAGS:
        problems.append(f"More than {MAX_HASHTAGS} hashtag.")
    if not re.search(r"\d", hook) and not words(hook) & NUMBER_WORDS:
        problems.append("No number in the first two lines.")
    if image_text and overlap(hook, image_text) >= OVERLAP_LIMIT:
        problems.append("The first two lines repeat the text on the image.")
    return problems


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("post")
    p.add_argument("--image-text", default="")
    a = p.parse_args()
    with open(a.post, encoding="utf-8") as f:
        problems = check(f.read(), a.image_text)
    if problems:
        print("Fix before publishing:")
        print("\n".join(f"- {x}" for x in problems))
        sys.exit(1)
    print("Passed. Now read it like a stranger would.")


if __name__ == "__main__":
    main()
