"""Video de muestra de ~70 s (sin audio; todo el mensaje va en texto): tienda rota → informe → tienda corregida → informe.
Sale de informes/ejemplo (escaneo real). Uso: python scripts/video_demo.py → web/demo.mp4"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from consent_check import informe as I  # noqa: E402

FONT, FONT_B = "C\\:/Windows/Fonts/segoeui.ttf", "C\\:/Windows/Fonts/segoeuib.ttf"


def captura_informe(scan: dict, destino: Path):
    from playwright.sync_api import sync_playwright
    h = destino.with_suffix(".html")
    h.write_text(I.html_informe(scan, "en"), encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1100, "height": 1000})
        pg.goto(h.resolve().as_uri())
        pg.screenshot(path=str(destino))
        b.close()


def plano(tmp: Path, n: int, img: Path | None, t1: str, t2: str, dur: float) -> Path:
    (tmp / f"a{n}.txt").write_text(t1, encoding="utf-8")
    (tmp / f"b{n}.txt").write_text(t2, encoding="utf-8")
    out = tmp / f"p{n}.mp4"
    texto = (f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xc9b2f2:fontsize=40:x=(w-tw)/2:y=h-118,"
             f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf6efe6:fontsize=30:x=(w-tw)/2:y=h-62")
    fade = f"fade=in:0:12,fade=out:st={dur - 0.5}:d=0.5"
    if img:
        cmd = ["-loop", "1", "-t", f"{dur}", "-i", str(img), "-vf",
               f"scale=1280:580:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:16:color=0x1b1310,{texto},{fade}"]
    else:
        cmd = ["-f", "lavfi", "-i", f"color=c=0x1b1310:s=1280x720:r=25:d={dur}", "-vf",
               f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xc9b2f2:fontsize=52:x=(w-tw)/2:y=h/2-60,"
               f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf6efe6:fontsize=32:x=(w-tw)/2:y=h/2+20,{fade}"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *cmd, "-r", "25", "-c:v", "libx264", "-pix_fmt", "yuv420p", out.name], cwd=tmp, check=True)
    return out


def main():
    ej = ROOT / "informes" / "ejemplo"
    tmp = ROOT / "informes" / "_video"
    tmp.mkdir(parents=True, exist_ok=True)
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    for v in ("mala", "corregida"):
        captura_informe(json.loads((ej / v / "escaneo.json").read_text(encoding="utf-8")), tmp / f"informe_{v}.png")
    m, b = res["mala"], res["corregida"]
    altas = sum(1 for h in m["hallazgos"] if h["gravedad"] == "alta")
    planos = [
        plano(tmp, 0, None, "Your cookie banner says “we respect your choice”.", "Tu banner dice «respetamos tu elección». ¿Es verdad?", 6),
        plano(tmp, 1, ej / "mala" / "banner.png", "Before any click: Google, Meta and TikTok already loaded.",
              "Antes de cualquier clic, Google, Meta y TikTok ya cargaron.", 14),
        plano(tmp, 2, tmp / "informe_mala.png", f"{len(m['hallazgos'])} findings, {altas} high: reject and GPC ignored.",
              f"{len(m['hallazgos'])} hallazgos, {altas} graves: se ignoran «rechazar» y GPC.", 14),
        plano(tmp, 3, ej / "corregida" / "banner.png", "Fixed: Accept and Reject, same size. Nothing loads until you choose.",
              "Corregida: Aceptar y Rechazar iguales. Nada carga hasta que eliges.", 14),
        plano(tmp, 4, tmp / "informe_corregida.png", f"{len(b['marketing_antes'])} marketing trackers before the choice · GPC respected.",
              f"{len(b['marketing_antes'])} trackers de marketing antes de elegir · GPC respetado.", 14),
        plano(tmp, 5, None, "pp10-verificador-consentimiento.vercel.app", "Free scan · Escaneo gratis · Jeremy López", 8),
    ]
    (tmp / "lista.txt").write_text("".join(f"file '{p.name}'\n" for p in planos), encoding="utf-8")
    dest = ROOT / "web" / "demo.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c:v", "libx264", "-crf", "26",
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest)], cwd=tmp, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(dest, f"{dest.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
