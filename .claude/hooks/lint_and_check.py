import json
import subprocess
import sys
from pathlib import Path


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    tool_input = payload.get("tool_input", {})

    if not isinstance(tool_input, dict):
        sys.exit(0)

    file_path = tool_input.get("file_path")

    if not file_path:
        sys.exit(0)

    path = Path(file_path)

    if not path.is_absolute():
        path = Path(payload.get("cwd", ".")) / path

    if not path.exists() or path.suffix != ".py":
        sys.exit(0)

    try:
        source = path.read_text(encoding="utf-8")
        compile(source, str(path), "exec")
    except (SyntaxError, UnicodeDecodeError) as error:
        print(f"Python syntax error: {error}", file=sys.stderr)
        sys.exit(2)

    normalized = path.as_posix().lower()

    if (
        normalized.endswith("pages/base_page.py")
        or "/tests/ui/" in normalized
    ) and "time.sleep(" in source:
        print(
            "ERROR: time.sleep() is forbidden in UI tests. "
            "Use Selenium explicit waits instead.",
            file=sys.stderr,
        )
        sys.exit(2)

    result = subprocess.run(
        [sys.executable, "-m", "ruff", "check", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr, file=sys.stderr)

    sys.exit(result.returncode)


if __name__ == "__main__":
    main()