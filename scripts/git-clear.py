#!/usr/bin/env python3

# clear local structure

import subprocess
import sys


def main() -> int:
    try:
        current_result = subprocess.run(
            ["git", "branch", "--show-current"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
        )
        if current_result.returncode != 0:
            return current_result.returncode

        current_branch = current_result.stdout.strip()
        if not current_branch:
            print("Cannot clear branches from a detached HEAD.", file=sys.stderr)
            return 1

        branches_result = subprocess.run(
            ["git", "branch", "--format=%(refname:short)"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
        )
        if branches_result.returncode != 0:
            return branches_result.returncode

        branches_to_delete = [
            branch
            for branch in branches_result.stdout.splitlines()
            if branch and branch != current_branch
        ]

        if branches_to_delete:
            delete_result = subprocess.run(
                ["git", "branch", "-D", *branches_to_delete],
                check=False,
            )
            if delete_result.returncode != 0:
                return delete_result.returncode

        return subprocess.run(
            ["git", "gc", "--aggressive", "--prune=all"],
            check=False,
        ).returncode
    except OSError as error:
        print(f"Failed to start Git: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
