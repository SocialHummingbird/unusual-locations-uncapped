"""Build the ten event paintings, ink stamps and card crops without network access."""
from html import escape
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "preview"))
from locations import LOCATIONS, TRAM, LAPS, WITNESSES, GOAT, WYVERN

# Each motif fits a square printer's block. Negative spaces are transparent.
BLOCKS = {
    "footprint": "M20 31Q7 44 27 62L31 82Q44 98 60 84L62 66Q88 51 79 35Q66 20 20 31ZM23 23Q5 30 10 11Q25 -3 27 15ZM33 21L31 6L43 3L45 18ZM51 18L50 4L62 6L61 19ZM67 22L69 9L80 14L77 27ZM83 31L86 20L96 27L91 36ZM26 41L55 35L40 43L55 48L33 52Z",
    "pocket": "M14 5H86V15H14ZM14 84H86V95H14ZM25 19H75V32L57 50L75 68V81H25V68L43 50L25 32ZM33 24H67V29L50 43L59 31H34ZM34 68L50 56L66 69L51 65L34 74Z",
    "derby": "M4 45H76L90 35L84 61H13ZM20 44L12 9L18 7L28 44ZM20 9L62 12L45 23L67 33L25 29ZM22 61A16 16 0 1 0 23 61ZM22 71A6 6 0 1 0 23 71ZM67 51A22 22 0 1 0 68 51ZM66 59A14 14 0 1 0 67 59ZM66 66A7 7 0 1 0 67 66Z",
    "glass": "M10 92L19 18L43 4L69 12L85 6L92 92ZM25 78L30 24L46 13L37 33ZM47 72L62 45L60 36L71 18L68 43L76 48ZM36 86L55 79L72 86Z",
    "strongbox": "M6 38Q0 11 24 9H80Q92 10 96 36L78 39L72 55L65 40L50 54L43 39L30 53L22 39ZM21 29L24 16L32 15L31 28ZM68 28V15L75 18L80 29ZM7 59L18 58L24 45L33 59L53 61L61 48L67 60L93 55L87 91H10ZM44 66L52 64L58 71L54 83H46Z",
    "colours": "M3 90L20 71L36 68L49 57L63 69L79 74L98 91ZM29 70L13 15L19 9L36 69ZM45 61V3H52L54 60ZM61 70L78 21L86 21L67 75ZM54 8L91 9L69 17L75 31L55 26ZM23 19L41 14L42 39L29 44ZM84 26L98 38L79 49ZM26 82L47 71L55 76L43 77Z",
    "sawbones": "M7 87L29 61L38 68L14 96ZM32 55L74 4L97 33L49 67ZM55 38L72 18L66 36ZM77 36L86 33L84 42ZM2 14L12 4L38 33L28 44ZM61 69L70 59L94 83L87 96Z",
    "altar": "M35 36Q5 0 10 47L21 34L19 53Q-7 35 9 14Q25 -5 46 29L54 29Q75 -5 91 14Q107 35 81 53L79 34L90 47Q95 0 65 36L80 49L64 52L61 76L49 95L36 74L34 52L19 49ZM31 38L70 38L64 44L37 44ZM38 52L48 56L42 60ZM62 52L52 56L58 60ZM43 72L56 72L50 81Z",
    "ribs": "M7 78Q-2 14 51 5L61 18Q16 13 7 78ZM21 84Q20 17 65 22L75 35Q37 26 21 84ZM38 91Q41 31 78 40L87 54Q53 39 38 91ZM55 95Q65 46 89 60L97 77Q75 55 55 95Z",
    "chains": "M4 20Q49 0 96 19L86 31L39 35L77 39L68 48L36 49L60 55L46 81L29 52L14 44L21 34ZM5 61L16 54L34 73L27 86L13 85ZM12 64L22 79L27 77ZM63 73L82 53L96 66L76 89L62 86ZM71 77L87 64L78 80ZM42 87L54 81L60 96Z",
    "bell": "M16 72L29 52Q25 16 44 16L50 4L57 16Q77 23 72 51L86 72ZM36 44L42 23L48 23ZM38 78H64Q53 103 38 78Z",
    "shoes":"M20 15L32 23Q0 78 51 76Q93 77 68 20L81 12Q120 91 51 95Q-18 90 20 15ZM17 46L23 48L20 55ZM74 45L82 43L80 54Z",
    "book":"M7 20L37 16L50 24L65 15L94 18L91 82L64 78L52 91L37 80L6 83ZM16 28L39 26L46 39L37 34L17 34ZM58 34L68 23L84 27L66 31ZM47 42L52 45L51 81Z",
    "medal":"M15 6L42 5L54 32L31 40ZM54 26L64 6H87L69 39ZM50 31L58 45L79 41L72 61L86 77L64 77L50 95L37 77L14 77L28 61L21 41L40 45ZM49 53L59 62L51 72L42 62Z",
    "helmet":"M9 63L17 49Q20 17 48 17L50 5L57 18Q80 22 83 49L92 63L65 62L60 83L48 93L43 63ZM30 43L43 25L38 47ZM21 52L75 50L78 55L19 58Z",
}
def convert(src, output, size):
    output.parent.mkdir(exist_ok=True,parents=True)
    subprocess.run(["magick",str(src),"-resize",size+"!","-strip","-define","png:exclude-chunks=date,time","PNG32:"+str(output)],check=True)

def block(key, name, colour, target, size):
    svg=HERE/"masters"/"stamps"/(name+".svg")
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 112 112" width="448" height="448"><path fill="{colour}" fill-rule="evenodd" d="{BLOCKS[key]}"/></svg>')
    target.parent.mkdir(exist_ok=True,parents=True)
    subprocess.run(["magick","-background","none",svg,"-resize",size,"-strip","PNG32:"+str(target)],check=True)

def package():
    body=[]
    ui=HERE/"ui"
    for n,site in enumerate(LOCATIONS[60:],61):
        art=site.art
        picture=ui/"eventpics/all"/(site.icon+".png")
        icon=ui/"buildings/icons"/(site.icon+".png")
        convert(HERE/"masters/paintings"/(art+".png"),picture,"380x214")
        block(art,art,"#100c09",icon,"74x74")
        body.append(f'<article><a href="masters/paintings/{art}.png"><img src="{picture.relative_to(HERE)}" alt="{escape(site.name)}"></a><footer><img src="{icon.relative_to(HERE)}" alt=""><h2>{n} · {escape(site.name)}</h2></footer></article>')
    cards=[]
    for key,art,name in [(GOAT,"goat","The Unslain Goat"),(WYVERN,"crag","The Crag-Eater"),(TRAM,"tram","The Last Tram to Nuln"),(LAPS,"lap","Da Last Lap Ladz"),(WITNESSES,"witness","The Witnesses")]:
        src=HERE/"masters/cards"/(art+".png")
        convert(src,ui/"units/icons"/(key+".png"),"60x130")
        cards.append(f'<a href="masters/cards/{art}.png"><img src="masters/cards/{art}.png" alt="{name}">{name}</a>')
    convert(HERE/"masters/cards/goat.png",ui/"campaign ui/agents/ulu_unslain_goat.png","128x128")
    for art in ("helmet","book","shoes","medal","bell","altar","strongbox"):
        block(art,"gold_"+art,"#e8c474",ui/"campaign ui/ancillaries"/("ulu_"+art+".png"),"64x64")
    for art in BLOCKS:
        block(art,"skill_"+art,"#f6d493",ui/"campaign ui/skills"/("ulu_"+art+".png"),"64x64")
    head=(HERE.parent/"batch-06/index.html").read_text().split('<main>')[0].replace("48–60","61–70").replace("painting or stamp","painting or portrait")
    (HERE/"index.html").write_text(head+'<main>'+'\n'.join(body)+'</main><footer style="align-items:start">'+"".join(cards)+'</footer></html>\n')
    subprocess.run(["magick","montage",*[ui/"eventpics/all"/(item.icon+".png") for item in LOCATIONS[60:]],"-tile","2x","-geometry","380x214+3+3","-background","#181410","-strip",HERE/"overview.png"],check=True)
    with ZipFile(ROOT/"dist-preview/Unusual Locations Uncapped - Art 61-70.zip","w") as out:
        for path in sorted(HERE.rglob("*")):
            if path.is_file() and path.suffix in (".md",".png",".svg",".html",".py"):
                out.writestr(ZipInfo(path.relative_to(HERE).as_posix()),path.read_bytes(),compress_type=ZIP_DEFLATED)

if __name__=="__main__":
    package()
