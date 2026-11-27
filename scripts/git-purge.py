#!/usr/bin/env python3

# clear the git commit history of the current branch

import subprocess
import sys


def main() -> int:
    try:
        branch_result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
        )
        if branch_result.returncode != 0:
            return branch_result.returncode

        branch = branch_result.stdout.strip()
        if not branch or branch == "HEAD":
            print("Cannot purge history from a detached HEAD.", file=sys.stderr)
            return 1

        commands = [
            ["git", "checkout", "--orphan", "latest"],
            ["git", "add", "."],
            ["git", "commit", "-m", "initial commit"],
            ["git", "branch", "-D", branch],
            ["git", "branch", "-m", branch],
            ["git", "push", "-f", "origin", branch],
        ]

        for command in commands:
            result = subprocess.run(command, check=False)
            if result.returncode != 0:
                return result.returncode

        return 0
    except OSError as error:
        print(f"Failed to start Git: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
