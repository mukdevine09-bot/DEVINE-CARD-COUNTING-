from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1]
source = root / "assets" / "icon.png"
res = root / "android" / "app" / "src" / "main" / "res"
if not source.exists() or not res.exists():
    raise SystemExit("Missing assets/icon.png or generated Android res folder")
img = Image.open(source).convert("RGBA")
# Android legacy launcher icons at standard densities.
for density, size in {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}.items():
    folder = res / f"mipmap-{density}"
    folder.mkdir(parents=True, exist_ok=True)
    icon = img.resize((size,size), Image.Resampling.LANCZOS)
    icon.save(folder / "ic_launcher.png", optimize=True)
    icon.save(folder / "ic_launcher_round.png", optimize=True)
# Remove adaptive-icon XML files so Android uses the supplied density PNGs.
for folder_name in ("mipmap-anydpi-v26", "mipmap-anydpi"):
    folder = res / folder_name
    if folder.exists():
        for filename in ("ic_launcher.xml", "ic_launcher_round.xml"):
            target = folder / filename
            if target.exists(): target.unlink()
print("Applied DEVINE BACCARAT AI launcher icon")
