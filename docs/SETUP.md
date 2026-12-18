# Install and connect Blender Art Director

## 1. Install the skill pack

Clone the repository into or beside your project:

```bash
git clone https://github.com/mehulvyas911-eng/blendercraft.git
cd blendercraft
python3 scripts/install.py --client all --project /path/to/your/project
```

Choose one client instead of `all` if you prefer: `cursor`, `claude`, `kiro`, or `codex`. The installer copies the canonical `.agents/skills/blender-art-director` skill and references into each native skill folder. Existing copies are skipped by default; add `--force` to replace. Restart/reload the coding agent after installation. Codex and Claude Code can also read the canonical repository skill directly when opened at this repository root.

Windows PowerShell:

```powershell
git clone https://github.com/mehulvyas911-eng/blendercraft.git
cd blendercraft
py -3 scripts/install.py --client cursor --project C:\path\to\your\project
```

## 2. Install Blender MCP

This skill pack provides art direction and workflow guidance; it does not bundle or fork a Blender MCP server. We recommend the maintained community project [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), which is third-party and not affiliated with the Blender Foundation.

Prerequisites in that project's current documentation include Blender 3.0+, Python 3.10+, and `uv`. Follow the official upstream installer for your OS, or use its manual steps:

```bash
# macOS/Linux
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh

# Windows PowerShell
irm https://www.mcp-for-blender.com/install.ps1 | iex
```

If you prefer not to run its installer, install `uv`, then use the upstream setup command:

```bash
uvx mcp-for-blender setup
```

The upstream setup can detect/configure supported MCP clients and install the Blender add-on. Review its source and prompts before accepting changes. For manual configuration, consult the upstream README for the exact current client-specific instructions; commands and paths can change by version.

## 3. Start Blender and verify

1. Open Blender and enable the **MCP for Blender** add-on in Preferences if it is not already enabled.
2. In the 3D Viewport, press `N`, open the **MCP for Blender** panel, and start/confirm its server if needed.
3. Restart your coding client so it loads the MCP server configuration.
4. Ask: `Inspect the active Blender scene and report the objects, units, and active camera. Do not change anything.`
5. Confirm the agent can list/use the live Blender MCP tools. Only then ask it to create or edit an asset.

Run one Blender MCP server instance at a time unless the upstream project specifically documents otherwise.

## 4. Client quick notes

- **Cursor:** copy the skill into `.cursor/skills/` (script does this) and configure MCP through Cursor Settings → MCP or `.cursor/mcp.json`.
- **Claude Code:** copy into `.claude/skills/`; add the MCP server with `claude mcp add blender uvx mcp-for-blender`.
- **Kiro:** copy into `.kiro/skills/`; configure the MCP server in Kiro's MCP settings or `.kiro/settings/mcp.json`, then reload the workspace.
- **Codex:** copy into `.agents/skills/`; add the server using `codex mcp add blender -- uvx mcp-for-blender`.

The exact MCP JSON schema and UI labels can change; prefer the client/upstream instructions bundled with your installed versions. Example project-scoped configs in this repository are starting points, not proof of successful runtime connection.

## Troubleshooting

- **Server not found:** verify `uvx` is available in the client process PATH; use its absolute path if necessary.
- **Tools missing:** restart the client and Blender; check the add-on's MCP panel and client MCP logs.
- **Agent only explains steps:** verify the skill folder exists at the selected client-native path and that the skill is enabled/readable.
- **Wrong scene/object edited:** stop, inspect scene/selection, and explicitly name the intended objects before retrying.
- **Exports look wrong:** re-open/re-import the exported file and verify scale, axis, normals, hierarchy and materials before accepting it.

See [MCP security notes](SECURITY.md) and upstream documentation before exposing Blender's MCP server to untrusted networks or executing generated code.
