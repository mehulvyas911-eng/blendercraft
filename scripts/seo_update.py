from pathlib import Path

path = Path(__file__).resolve().parents[1] / "site" / "index.html"
html = path.read_text()
old = '''<meta name="theme-color" content="#0b1018"><meta name="description" content="A senior Blender technical-art agent skill for Cursor, Claude Code, Kiro and Codex, with MCP-powered workflows from blockout to game-engine export.">
<meta property="og:title" content="BlenderCraft — Technical art, directed"><meta property="og:description" content="Give your agent an art brief. Get a real Blender workflow."><meta property="og:image" content="assets/hero-workbench.jpg">
<title>BlenderCraft — Technical art, directed</title>
<link rel="icon" href="assets/manus-mark.png">'''
new = '''<meta name="theme-color" content="#0b1018">
<meta name="description" content="Blender MCP skills for Cursor, Claude Code, Kiro and Codex: modeling, sculpting, UVs, lookdev, reference matching and game-engine export.">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BlenderCraft">
<meta property="og:title" content="Blender MCP Skills for Cursor, Claude Code, Kiro & Codex">
<meta property="og:description" content="A senior Blender technical-art agent for modeling, sculpting, reference matching and game-ready export.">
<meta property="og:image" content="https://raw.githubusercontent.com/mehulvyas911-eng/blendercraft/main/assets/hero-workbench.png">
<meta property="og:image:alt" content="Cinematic sci-fi hard-surface asset on a dark Blender-style workbench">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Blender MCP Skills for Cursor, Claude Code, Kiro & Codex">
<meta name="twitter:description" content="Give your agent an art brief. Get a real Blender MCP workflow from blockout to export.">
<meta name="twitter:image" content="https://raw.githubusercontent.com/mehulvyas911-eng/blendercraft/main/assets/hero-workbench.png">
<link rel="preload" as="image" href="assets/hero-workbench.jpg" fetchpriority="high">
<link rel="icon" href="assets/manus-mark.png">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"CreativeWork","name":"BlenderCraft — Blender MCP Technical Art Skills","description":"An open-source Blender technical-art agent skill pack for Cursor, Claude Code, Kiro and Codex, covering modeling, sculpting, retopology, UVs, materials, lighting, reference matching, optimization and game-engine export.","inLanguage":"en","license":"https://opensource.org/license/mit","codeRepository":"https://github.com/mehulvyas911-eng/blendercraft","author":{"@type":"Person","name":"Mehul Vyas","url":"https://github.com/mehulvyas911-eng"}}</script>'''
if old not in html:
    raise SystemExit("Expected metadata block not found; refusing a blind edit")
html = html.replace(old, new)
html = html.replace('<h1>Make Blender<br><span>move at your speed.</span></h1>', '<h1>Blender MCP art<br><span>skills that ship.</span></h1>')
html = html.replace('Give your coding agent an art brief in plain English. BlenderCraft plans, builds, checks the scene, and takes the work toward a production-ready handoff.', 'Give Cursor, Claude Code, Kiro or Codex a Blender art brief in plain English. BlenderCraft routes modeling, sculpting, UVs, materials, lighting and game-engine export through Blender MCP.')
html = html.replace('<img src="assets/feature-scene.jpg" alt="Cinematic Blender scene with hard-surface panel, weathered architecture and game prop">', '<img src="assets/feature-scene.jpg" alt="Blender technical-art scene with a hard-surface panel, weathered environment and game prop" width="1408" height="792" loading="lazy" decoding="async">')
path.write_text(html)
print("SEO metadata and semantic content updated; canonical omitted until a real site URL exists.")
