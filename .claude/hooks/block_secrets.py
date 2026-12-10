import json
import re
import sys

SECRET_PATTERNS = [
    re.compile(
        r"""(?i)\b(api[_-]?key|secret[_-]?key|password|passwd|access[_-]?token)\b"""
        r"""\s*[:=]\s*["']([^"']{12,})["']"""
    ),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]

PLACEHOLDERS = (
    "your_",
    "your-",
    "example",
    "placeholder",
    "changeme",
    "change_me",
    "dummy",
    "test",
    "xxxxx",
)


def contains_secret(text: str) -> bool:
    for pattern in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            value = (
                match.group(2)
                if match.lastindex and match.lastindex >= 2
                else match.group(0)
            )

            if not any(word in value.lower() for word in PLACEHOLDERS):
                return True

    return False


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    tool_input = payload.get("tool_input", {})

    if not isinstance(tool_input, dict):
        sys.exit(0)

    content = "\n".join(
        str(tool_input.get(field, ""))
        for field in ("content", "new_string")
    )

    if contains_secret(content):
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "deny",
                        "permissionDecisionReason": (
                            "Possible hardcoded secret detected. "
                            "Use an environment variable instead."
                        ),
                    }
                }
            )
        )


if __name__ == "__main__":
    main()