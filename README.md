<p align="center"><img src="assets/manus-mark.png" width="48" alt="Manus acknowledgement mark"></p>
<h1 align="center">BlenderCraft</h1>
<p align="center"><strong>A senior technical-art agent skill for Blender, powered by MCP.</strong><br>From plain-English art brief to inspected scene, visual iteration, and production-ready handoff.</p>

<p align="center">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-66d6b0.svg"></a>
  <img alt="Blender" src="https://img.shields.io/badge/Blender-3.0%2B-ea7b32.svg">
  <img alt="Agent clients" src="https://img.shields.io/badge/clients-Cursor%20%7C%20Claude%20Code%20%7C%20Kiro%20%7C%20Codex-8b7df6.svg">
  <a href="https://github.com/claude?tab=achievements"><img alt="Claude GitHub achievements" src="https://img.shields.io/badge/Claude-GitHub%20profile-cc785c.svg"></a>
</p>

<p align="center"><strong>Project maintainer &amp; AI collaborators</strong></p>
<table align="center">
  <tr>
    <td align="center"><a href="https://github.com/mehulvyas911-eng"><img src="assets/mehul-avatar.png" width="56" height="56" alt="Mehul Vyas personal logo from his GitHub profile"><br><strong>Mehul Vyas</strong><br><sub>Project maintainer</sub></a></td>
    <td align="center"><img src="assets/manus-mark.png" width="56" height="56" alt="Manus logo"><br><strong>Manus</strong><br><sub>AI collaborator</sub></td>
    <td align="center"><a href="https://claude.ai"><img src="assets/claude-mark.png" width="56" height="56" alt="Claude logo"><br><strong>Claude</strong><br><sub>AI collaborator</sub></a></td>
  </tr>
</table>
<p align="center"><sub>Logos identify the maintainer and AI tools used; no endorsement or sponsorship is implied.</sub></p>

![BlenderCraft technical art hero](assets/hero-workbench.png)

> BlenderCraft is an original, compact skill pack inspired by the problem space of [arjun988/blender-skills](https://github.com/arjun988/blender-skills). It does not copy that repository's skill content. BlenderCraft provides a central art director and focused production playbooks.

## Install in under a minute

```bash
git clone https://github.com/mehulvyas911-eng/blendercraft.git
cd blendercraft
python3 scripts/install.py --client all --project /path/to/your/project
```

Connect the [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) add-on/server, restart Blender and your agent, and ask it to inspect the active scene. The skill works from `.cursor/skills/`, `.claude/skills/`, `.kiro/skills/`, or `.agents/skills/`. See [Quick Start](QUICKSTART.md) and [full setup](docs/SETUP.md).

## Production routes

| Need | Playbook |
|---|---|
| Hard-surface props and manufactured forms | [Hard surface](.agents/skills/blender-art-director/references/hard-surface.md) |
| Characters, creatures, sculpting and retopo | [Character](.agents/skills/blender-art-director/references/character.md) |
| Modular environments and world-building | [Environment](.agents/skills/blender-art-director/references/environment.md) |
| Horror, stylized and realistic direction | [Style direction](.agents/skills/blender-art-director/references/style-direction.md) |
| Analyze an image, compare renders, refine the match | [Reference matching](.agents/skills/blender-art-director/references/reference-match.md) |
| UVs, materials, budgets, optimization and engine export | [Production pipeline](.agents/skills/blender-art-director/references/production-pipeline.md) |

The router scopes work to the request: blockout and inspect first, detail only after the silhouette works, and verify the final scene/export rather than merely narrating steps. It checks the live Blender MCP tool list rather than assuming every server exposes the same features.

![BlenderCraft environment and asset artwork](assets/feature-scene.png)

## Docs

- [Setup and client configuration](docs/SETUP.md)
- [Quick start prompts](QUICKSTART.md)
- [Security notes](docs/SECURITY.md)
- [Free SEO and indexing workflow](docs/SEO.md)
- [Free discovery and marketing plan](docs/MARKETING.md)
- [Contributor and AI-tool acknowledgement](CONTRIBUTORS.md)
- [Live documentation site](https://mehulvyas911-eng.github.io/blendercraft/)

## Connection and scope

This repository contains agent instructions and client configuration examples. It does not include Blender itself or the MCP server/add-on. We recommend the upstream [MCP for Blender](https://github.com/ahujasid/mcp-for-blender); follow that project's current instructions. MCP for Blender is community-maintained and is not affiliated with the Blender Foundation.

## Acknowledgements

Maintained by [Mehul Vyas](https://github.com/mehulvyas911-eng). Built with AI co-authorship from Manus and Claude, credited via `Co-authored-by` commit trailers; this acknowledgement does not claim either service's GitHub account endorsed the project. See [CONTRIBUTORS.md](CONTRIBUTORS.md). The Claude badge links to its public achievements page.

## License

MIT. See [LICENSE](LICENSE).
