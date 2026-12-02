"""Narrow documentation extraction; textual correspondence is not semantic proof."""
import html
import re
import unicodedata


def normalize(text):
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKC", html.unescape(text)).lower())


def imports(text, slug):
    found = set()
    # A truncated preview must never consume a subsequent code block or prose.
    for block in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        for names, source in re.findall(r"import\s*\{([^}]+)\}\s*from\s*[\"']([^\"']+)", block):
            if source.endswith('/'+slug) or slug == 'toast' and source.endswith('/sonner'):
                found.update(re.findall(r"\b[A-Za-z][A-Za-z0-9_]*\b", names))
    return sorted(found - {'type'})


def prose_claims(source):
    source = re.sub(r"^---.*?---", "", source, flags=re.S)
    source = re.sub(r"```.*?```", "", source, flags=re.S)
    result = []
    for block in re.split(r"\n\s*\n", source):
        text = block.strip()
        if text and text[0].isalpha() and len(text) > 45 and not text.startswith('import ') and not any(x in text for x in ['<','>','{/*']):
            result.append(text)
    return result


def headings(text, website=False):
    return re.findall(r"^#{2,3} \[([^]]+)" if website else r"^#{2,3} (.+)", text, re.M)
