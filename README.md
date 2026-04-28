# 🤖 AI Commit Msg Generator

<p align="center">
  <img src="https://img.shields.io/badge/Git-Automation-f14e32.svg" alt="Git">
  <img src="https://img.shields.io/badge/Conventional-Commits-yellow.svg" alt="Commits">
</p>

Never write a bad commit message again. This tool hooks directly into your Git workflow, analyzes your staged diffs, and generates clean, standard conventional commit messages using AI heuristics.

## ⚡ Setup
```bash
git clone https://github.com/P1Piyush/ai-commit-msg.git
cd ai-commit-msg
chmod +x hook.py
```

## 🚀 Usage
Stage your files and let the script write your message!
```bash
git add .
python3 hook.py
```

## ⚙️ How It Works
The script runs `git diff --cached`, parses the structural changes (AST parsing, function additions, imports), and maps them to standard conventional commit prefixes (`feat`, `fix`, `chore`, `refactor`).
