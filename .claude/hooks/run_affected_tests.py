import subprocess
import sys
from pathlib import Path


def get_changed_files() -> list[str]:
    commands = [
        ["git", "diff", "--name-only"],
        ["git", "diff", "--cached", "--name-only"],
    ]

    changed = set()

    for command in commands:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )

        if result.returncode == 0:
            changed.update(result.stdout.splitlines())

    return sorted(changed)


def main() -> None:
    changed_files = get_changed_files()

    test_files = [
        file
        for file in changed_files
        if file.startswith("tests/")
        and Path(file).name.startswith("test_")
        and file.endswith(".py")
        and Path(file).exists()
    ]

    if not test_files:
        print("No changed test files found. Verification skipped.")
        return

    print("Running affected tests:")

    for file in test_files:
        print(f" - {file}")

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-v", *test_files],
        check=False,
    )

    if result.returncode != 0:
        print("Affected tests failed.")
        sys.exit(result.returncode)

    print("All affected tests passed.")


if __name__ == "__main__":
    main()