from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1]
site_assets = root / "site" / "assets"
site_assets.mkdir(parents=True, exist_ok=True)
for name in ("hero-workbench", "feature-scene"):
    image = Image.open(root / "assets" / f"{name}.png").convert("RGB")
    image.save(site_assets / f"{name}.jpg", quality=88, optimize=True, progressive=True)
for name in ("manus-mark.ico",):
    (site_assets / name).write_bytes((root / "assets" / name).read_bytes())
page = root / "site" / "index.html"
text = page.read_text()
text = text.replace("url('../assets/", "url('assets/")
text = text.replace('src="../assets/', 'src="assets/')
text = text.replace('href="../assets/', 'href="assets/')
text = text.replace('href="../docs/SETUP.md"', 'href="https://github.com/mehulvyas911-eng/blendercraft/blob/main/docs/SETUP.md"')
text = text.replace('href="../.agents/skills/blender-art-director/references/', 'href="https://github.com/mehulvyas911-eng/blendercraft/blob/main/.agents/skills/blender-art-director/references/')
text = text.replace('href="../CONTRIBUTORS.md"', 'href="https://github.com/mehulvyas911-eng/blendercraft/blob/main/CONTRIBUTORS.md"')
text = text.replace("assets/hero-workbench.png", "assets/hero-workbench.jpg")
text = text.replace("assets/feature-scene.png", "assets/feature-scene.jpg")
page.write_text(text)
print("Site assets optimized and links made Pages-safe")
