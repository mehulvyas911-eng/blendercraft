# Quick start

```bash
git clone https://github.com/mehulvyas911-eng/blendercraft.git
cd blendercraft
python3 scripts/install.py --client all --project /path/to/your/project
```

Install and connect [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) using [the setup guide](docs/SETUP.md), then restart Blender and your agent. Confirm the agent can inspect the active scene before asking it to edit.

Try one of these briefs:

- `Create a polished low-poly lantern prop for a cozy game. Keep the silhouette readable, use three materials, and save a Blender file plus a GLB in exports/.`
- `Analyze this reference first, then block out the corridor. Match its camera and value grouping; show me a comparison after blockout before adding detail.`
- `Make this character mesh ready for retopology review. Identify deformation zones and point out topology risks; don't destroy the sculpt.`
- `Prepare the selected modular wall kit for Unreal. Check scale, pivots, naming, normals and material slots; report anything you cannot verify before export.`

Read [full setup instructions](docs/SETUP.md) and [project README](README.md).
