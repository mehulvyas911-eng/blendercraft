# Contributing

Contributions should improve a workflow that an agent can apply in a real Blender session. Keep the director skill concise and route variant-specific material to a reference playbook. Prefer actionable production criteria over step-by-step UI lessons.

Before a pull request, test `python3 scripts/install.py --client all --project /tmp/blendercraft-check`, validate JSON configs, and run the skill validator. Include a concrete example brief and explain the expected output or quality gate. Do not commit Blender project files, personal references, API keys, or generated files containing private user data.

Be explicit about which Blender MCP implementation/version you tested. Avoid claims of guaranteed support for every agent release: client skill discovery and MCP configuration may change. Credit tools accurately and do not use another contributor's GitHub identity without their authorization. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
