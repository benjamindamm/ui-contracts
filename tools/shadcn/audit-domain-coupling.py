"""Inventory runtime/source identity coupling without banning lawful provenance prose."""

import json, re, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "libraries/shadcn"


def read(p):
    return json.loads(p.read_text())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


FILES = [
    "component.json",
    "interface.json",
    "layout.css",
    "stories.json",
    "accessibility.html",
    "accessibility.rules.json",
    "behavior.scxml",
    "ux.json",
]
PATTERNS = {
    "source-dom-selector": r"\[\s*data-figma-(?:node|page)\b",
    "source-css-class": r'\.figma-[a-zA-Z0-9_-]+|class\s*=\s*["\'][^"\']*\bfigma-',
    "source-css-property": r"--figma-[a-zA-Z0-9_-]+",
    "source-anatomy-id": r'"source-\d+-\d+"\s*:',
    "source-native-token-reference": r"(?:/native/|\{native\.)",
    "source-specimen-story": r'"(?:figmaNode|figmaPage)"\s*:|"id"\s*:\s*"figma-\d',
}


def audit():
    rows = []
    for ref in read(LIB / "library.json")["components"].values():
        f = (LIB / ref).parent
        findings = []
        for filename in FILES:
            p = f / filename
            if not p.exists():
                continue
            text = p.read_text()
            for code, pattern in PATTERNS.items():
                matches = list(re.finditer(pattern, text))
                if matches:
                    findings.append(
                        {
                            "file": filename,
                            "code": code,
                            "count": len(matches),
                            "examples": [
                                {
                                    "line": text.count("\n", 0, m.start()) + 1,
                                    "text": m.group(0),
                                }
                                for m in matches[:3]
                            ],
                        }
                    )
        record = read(f / "validation/completeness.json")
        native = [
            key
            for key, value in record["requirements"].items()
            if "/native/" in json.dumps(value)
        ]
        if native:
            findings.append(
                {
                    "file": "validation/completeness.json",
                    "code": "source-coordinate-visual-coverage",
                    "requirements": native,
                }
            )
        rows.append(
            {
                "family": f.name,
                "status": read(f / "component.json")["status"],
                "findings": findings,
                "leadingHashes": {
                    name: sha(f / name) for name in FILES if (f / name).exists()
                },
            }
        )
    tokens = read(LIB / "tokens.json")
    tokenEvidence = {
        "nativeCoordinateGroupPresent": "native" in tokens,
        "embeddedSourceVariableMetadata": len(
            re.findall("org.ui-contracts.figma", (LIB / "tokens.json").read_text())
        ),
        "sha256": sha(LIB / "tokens.json"),
    }
    return {
        "format": "shadcn-domain-coupling-audit/1",
        "scope": "Known source-derived runtime identities and visual coverage; lawful source citations and frozen evidence are not forbidden. Semantic adequacy requires separate per-family review.",
        "families": rows,
        "counts": {
            "families": len(rows),
            "affectedFamilies": sum(bool(r["findings"]) for r in rows),
            "findings": sum(len(r["findings"]) for r in rows),
        },
        "tokens": tokenEvidence,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
