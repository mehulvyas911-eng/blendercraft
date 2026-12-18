# Security notes

Blender MCP can execute operations in a live Blender process; some implementations expose Python execution or file/network access. Treat generated code, external MCP servers, add-ons, and project files as executable/trusted-code boundaries.

- Install the server and add-on only from the maintained upstream source; inspect release changes and permissions.
- Keep MCP on local stdio where possible. Do not expose unauthenticated sockets or ports to the public internet.
- Use trusted project files and review scripts before execution. Back up important `.blend` files before bulk or destructive edits.
- Do not place API keys, secrets, private images, or credentials in prompts, committed configs, or generated scripts.
- Prefer project-scoped configs; review changes before accepting any installer edits.
- This skill instructs agents to inspect tools and target objects, preserve unrelated scene content, and avoid destructive changes without confirmation. It cannot enforce access control or sandbox Blender itself.

Report security issues privately to the repository owner before public disclosure.
