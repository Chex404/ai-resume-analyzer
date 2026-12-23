import re
from functools import lru_cache

from app.services.constants import CASE_SENSITIVE_SKILLS, SKILL_VARIANTS, SKILLS_DB

# Links and email addresses are not evidence of a skill ("github.com/me").
_LINKS = re.compile(r"\S+@\S+|https?://\S+|\b(?:[\w-]+\.)+(?:com|org|io|in|net)/\S*")

# A skill must not be part of a longer word: "java" is not in "javascript",
# "sql" is not in "mysql", and "r" is not in "R&D".
_START = r"(?<![\w&])"
_END = r"(?![\w+#&])"


def _spelling_to_regex(spelling: str) -> str:
    # "object oriented", "object-oriented" and a line break are all the same.
    words = [re.escape(word) for word in re.split(r"[\s-]+", spelling)]
    regex = r"[\s-]+".join(words)
    return regex + "s?" if spelling.lower().endswith("api") else regex


@lru_cache(maxsize=None)
def _skill_pattern(skill: str) -> re.Pattern:
    key = skill.lower()
    if key in CASE_SENSITIVE_SKILLS:
        spellings, flags = CASE_SENSITIVE_SKILLS[key], 0
    else:
        spellings, flags = [key, *SKILL_VARIANTS.get(key, [])], re.IGNORECASE
    options = "|".join(_spelling_to_regex(s) for s in spellings)
    return re.compile(f"{_START}(?:{options}){_END}", flags)


def extract_skills(text: str, skill_set=None) -> list[str]:
    """
    Return the skills mentioned in the text, sorted alphabetically.

    Pass the original text, not the output of clean_text(): cleaning removes the
    punctuation in "C++" or "Node.js" and the capitals that tell "Go" from "go".
    """
    if not text:
        return []

    text = _LINKS.sub(" ", text)
    return sorted(s for s in (skill_set or SKILLS_DB) if _skill_pattern(s).search(text))
