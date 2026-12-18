from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1]
site_assets = root / "site" / "assets"
site_assets.mkdir(parents=True, exist_ok=True)

hero = Image.open(root / "assets" / "hero-workbench.png").convert("RGB")
hero.thumbnail((1800, 1100), Image.Resampling.LANCZOS)
hero.save(site_assets / "hero-workbench.jpg", quality=82, optimize=True, progressive=True)
# Narrow crop keeps the beacon visible behind the text gradient on phones.
w, h = Image.open(root / "assets" / "hero-workbench.png").size
crop_w = int(h * 0.8)
left = min(max(int(w * 0.46), 0), w - crop_w)
mobile = Image.open(root / "assets" / "hero-workbench.png").convert("RGB").crop((left, 0, left + crop_w, h))
mobile.thumbnail((900, 1125), Image.Resampling.LANCZOS)
mobile.save(site_assets / "hero-workbench-mobile.jpg", quality=80, optimize=True, progressive=True)
feature = Image.open(root / "assets" / "feature-scene.png").convert("RGB")
feature.thumbnail((1200, 675), Image.Resampling.LANCZOS)
feature.save(site_assets / "feature-scene.jpg", quality=82, optimize=True, progressive=True)
logo = Image.open(root / "assets" / "manus-mark.ico").convert("RGBA")
logo.resize((32, 32), Image.Resampling.LANCZOS).save(site_assets / "manus-mark.png", optimize=True)

page = root / "site" / "index.html"
text = page.read_text()
text = text.replace("url('assets/hero-workbench.jpg') 58% center/cover no-repeat", "url('assets/hero-workbench-mobile.jpg') 58% center/cover no-repeat")
text = text.replace('.feature img{width:100%;border-radius:16px;', '.feature img{width:100%;height:auto;border-radius:16px;')
text = text.replace('<div class="flow" aria-label="Production sequence">', '<div class="flow" role="group" aria-label="Production sequence">')
text = text.replace('https://raw.githubusercontent.com/mehulvyas911-eng/blendercraft/main/assets/hero-workbench.png', 'https://raw.githubusercontent.com/mehulvyas911-eng/blendercraft/main/site/assets/hero-workbench.jpg')
text = text.replace('<link rel="preload" as="image" href="assets/hero-workbench.jpg" fetchpriority="high">', '<link rel="preload" as="image" href="assets/hero-workbench.jpg" media="(min-width:781px)" fetchpriority="high"><link rel="preload" as="image" href="assets/hero-workbench-mobile.jpg" media="(max-width:780px)" fetchpriority="high">')
page.write_text(text)
for name in ("hero-workbench.png", "feature-scene.png"):
    unused = site_assets / name
    if unused.exists():
        unused.unlink()
print("Responsive SEO assets optimized")
