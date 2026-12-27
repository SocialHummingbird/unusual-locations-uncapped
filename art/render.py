"""Render the launcher thumbnail separately from the cover artwork."""
import base64
import subprocess
from pathlib import Path

ART = Path(__file__).resolve().parent
WORKSHOP = ART.parent / "workshop"


def render(source, output):
    subprocess.run(["rsvg-convert", "-w", "640", "-h", "640", "-o", str(output)],
                   input=source.encode(), check=True)


def campaign_image(data, media, width, height, crop, emblem, output):
    source = (ART / "front.svg").read_text()
    image = f"data:image/{media};base64," + base64.b64encode(data).decode()
    for key, value in {"CROP": crop, "WIDTH": width, "HEIGHT": height, "CAMPAIGN": image}.items():
        source = source.replace(f"@{key}@", str(value))
    render(source.replace("<!-- EMBLEM -->", emblem), WORKSHOP / "r2" / output)


if __name__ == "__main__":
    (WORKSHOP / "r1").mkdir(parents=True, exist_ok=True)
    (WORKSHOP / "r2").mkdir(parents=True, exist_ok=True)
    render((ART / "launcher.svg").read_text(), WORKSHOP / "uncapped_unusual_locations.png")
    original = (ART / "r1-launcher.svg").read_text()
    emblem = original[original.index('<g fill="#d1af66">'):original.index("</svg>")]
    painting = (ART / "workshop-cover.png").read_bytes()
    image = "data:image/png;base64," + base64.b64encode(painting).decode()
    cover = (ART / "cover.svg").read_text().replace("@OBSERVATORY@", image).replace("<!-- EMBLEM -->", emblem)
    render(cover, WORKSHOP / "r1/cover.png")
    campaign_image((ART / "lothern.jpg").read_bytes(), "jpeg", 1920, 1080, "632 0 727 727", emblem, "front.png")
    scene = ART.parent / "preview/evidence/batch-04/discovery/31.webp"
    marienburg = subprocess.check_output(["magick", scene, "png:-"])
    campaign_image(marienburg, "png", 1600, 900, "490 200 443 443", emblem, "cover.png")
