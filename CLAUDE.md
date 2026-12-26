# Project rules
- Activate the environment first: `source .venv/bin/activate`
- Before you say you are done, run: `python -m pytest -v && ruff check . && bandit -r clinics -q`
- Never put real patient names or phone numbers in tests, logs or commits.
- Do one task at a time. If you notice other problems, tell me and do not fix them.
