"""Render the launcher, Workshop cover and campaign front from one emblem."""
import base64
import subprocess
from pathlib import Path

ART = Path(__file__).resolve().parent
WORKSHOP = ART.parent / "workshop"


def render(source, output):
    subprocess.run(["rsvg-convert", "-w", "640", "-h", "640", "-o", str(output)],
                   input=source.encode(), check=True)


if __name__ == "__main__":
    (WORKSHOP / "r1").mkdir(parents=True, exist_ok=True)
    (WORKSHOP / "r2").mkdir(parents=True, exist_ok=True)
    launcher = (ART / "launcher.svg").read_text()
    render(launcher, WORKSHOP / "uncapped_unusual_locations.png")
    emblem = launcher[launcher.index('<g fill="#d1af66">'):launcher.index("</svg>")]
    painting = (ART / "workshop-cover.png").read_bytes()
    image = "data:image/png;base64," + base64.b64encode(painting).decode()
    cover = (ART / "cover.svg").read_text().replace("@OBSERVATORY@", image).replace("<!-- EMBLEM -->", emblem)
    render(cover, WORKSHOP / "r1/cover.png")
    campaign = "data:image/jpeg;base64," + base64.b64encode((ART / "lothern.jpg").read_bytes()).decode()
    front = (ART / "front.svg").read_text().replace("@CAMPAIGN@", campaign).replace("<!-- EMBLEM -->", emblem)
    render(front, WORKSHOP / "r2/front.png")
