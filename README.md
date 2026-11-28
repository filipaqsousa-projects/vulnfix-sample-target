# vulnfix-sample-target

Small FastAPI service with fully pinned dependencies from early 2024 (31 known findings).
It is the **target** for the `vulnfix` remediation agent, which opens pull requests here
that upgrade the vulnerable packages.

- Pull requests in this repo are created by the agent after human approval. Nothing is merged automatically.
- Project that creates them: https://github.com/filipaqsousa-projects/agentic-vulnerability-remediation.
- Do not use this app in production. The old versions are intentional.
