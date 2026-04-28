#!/usr/bin/env python3
import subprocess
import sys

def get_git_diff() -> str:
    result = subprocess.run(["git", "diff", "--cached"], capture_output=True, text=True)
    return result.stdout

def generate_commit_message(diff: str) -> str:
    if not diff:
        return ""
    # Simulated AI logic
    if "def " in diff or "function " in diff:
        return "feat: add core functional logic"
    elif "import" in diff:
        return "chore: update dependencies"
    return "fix: resolve minor code issues"

def main():
    diff = get_git_diff()
    if not diff:
        print("No staged changes found.")
        sys.exit(1)
    
    msg = generate_commit_message(diff)
    print(f"\n🤖 AI Suggested Commit Message:\n\n{msg}\n")

if __name__ == "__main__":
    main()
