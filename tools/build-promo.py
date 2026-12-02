"""Render the GitHub Pages landing page and its translated routes."""
from html import escape
from pathlib import Path
from string import Template
import json

root = Path(__file__).resolve().parent.parent
site = "https://ki-84.github.io/chinese-loop-support/"
rtl = {"ar", "fa", "he", "ur"}
fields = (
    "native language try course room question bye hello thanks correct store support privacy"
).split()
interface = {}
for line in (root / "tools/promo-ui.txt").read_text().splitlines():
    code, *values = line.split("|")
    assert len(values) == len(fields), code
    interface[code] = dict(zip(fields, values))

marketing = {
    code: [item.replace("\n", " ") for item in copy]
    for code, *copy in json.loads((root / "tools/promo-copy.json").read_text())
}
counts = dict(line.split("|", 1) for line in (root / "tools/promo-counts.txt").read_text().splitlines())
assert len(interface) == 33 and interface.keys() == marketing.keys() == counts.keys()

def route(code):
    return "" if code == "ja" else f"l/{code}/"

def alternate_links(code):
    tags = [f'<link rel="canonical" href="{site}{route(code)}">']
    tags.extend(
        f'<link rel="alternate" hreflang="{lang}" href="{site}{route(lang)}">'
        for lang in interface
    )
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{site}">')
    return "\n  ".join(tags)

def language_menu(code, prefix):
    label = escape(interface[code]["language"])
    current = escape(interface[code]["native"])
    links = []
    for other, entry in interface.items():
        destination = prefix + (route(other) or "./")
        direction = "rtl" if other in rtl else "ltr"
        selected = ' aria-current="page"' if other == code else ""
        links.append(
            f'<a href="{destination}" lang="{other}" hreflang="{other}" '
            f'dir="{direction}"{selected}>{escape(entry["native"])}</a>'
        )
    return (
        f'<details class="language-picker"><summary aria-label="{label} · {current}">'
        f'<span aria-hidden="true">{label}</span> <bdi>{current}</bdi></summary>'
        f'<div class="language-links">{"".join(links)}</div></details>'
    )

template = Template((root / "tools/promo.html").read_text())
for code, labels in interface.items():
    (hero, hero_detail, match, match_detail, choose, choose_detail,
     words, words_detail, speak, speak_detail, collect, collect_detail) = marketing[code]
    prefix = "" if code == "ja" else "../../"
    direction = "rtl" if code in rtl else "ltr"
    room_copy = collect_detail
    description = hero_detail
    course_body = choose_detail
    if code == "ja":
        description = "港町の物語「小港日和」で、ロンロンと一緒に中国語。絵でことばを覚え、ゲームで思い出し、会話で使う。1回約5分のレッスンです。"
        course_body = "数字や曜日、時間の言い方から、注文、旅行、職場での会話へ。前に習ったことばも、新しい場面でまた使います。その回で間違えた問題は、最後にもう一度練習できます。"
        room_copy = "章をクリアするたびに、街の思い出がひとつ増えます。集めた品に触れると、中国語の名前とその品にまつわる文化を学べます。"
    copy = {
        **labels,
        "url": site + route(code),
        "title": f"Chinese Loop | {hero}",
        "description": description,
        "hero": hero,
        "skip": labels["try"],
        "sample_title": labels["try"],
        "sample_alt": "",
        "listen": speak,
        "harbor_alt": "",
        "mascot_alt": "",
        "course_title": labels["course"],
        "course_count": counts[code],
        "course_body": course_body,
        "prepare_title": words,
        "prepare_copy": words_detail,
        "prepare_alt": "",
        "game_title": match,
        "game_copy": match_detail,
        "game_alt": "",
        "dialogue_title": speak,
        "dialogue_copy": speak_detail,
        "dialogue_alt": "",
        "room_copy": room_copy,
        "room_alt": labels["room"],
        "device": "iPhone · iOS 26+",
        "direction": direction,
        "prefix": prefix,
        "help_anchor": "" if code == "ja" else "#english",
    }
    images = ("prepare", "game", "dialogue")
    for name in images:
        filename = f"assets/lesson-{name}.webp" if code == "ja" else f"{name}.webp"
        image = root / route(code) / filename
        assert image.is_file(), image
        copy[name + "_image"] = filename
    safe = {key: escape(value, quote=True) for key, value in copy.items()}
    safe.update(
        html_open=f'<html lang="{code}" dir="{direction}">',
        alternate_links=alternate_links(code),
        language_menu=language_menu(code, prefix),
    )
    destination = root / route(code)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(template.substitute(safe), encoding="utf-8")
