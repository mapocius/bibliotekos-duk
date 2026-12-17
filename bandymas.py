"""Pakartoja 20 klausimų bandymą. Prieš paleidžiant užrašyti atsakymai yra JSON faile."""

import json
from pathlib import Path

from chatbot import atsakyti


def bandyti():
    failas = Path(__file__).with_name("bandymas.json")
    for testas in json.loads(failas.read_text(encoding="utf-8")):
        tikras, panasumas = atsakyti(testas["klausimas"])
        balas = int(tikras == testas["laukiamas"])
        yield {**testas, "tikras": tikras, "panasumas": panasumas, "balas": balas}


if __name__ == "__main__":
    rezultatai = list(bandyti())
    for r in rezultatai:
        print(f"{r['id']}  {r['klausimas']}")
        print(f"  Gauta: {r['tikras']}")
        if not r["balas"]:
            print(f"  Laukta: {r['laukiamas']}")
        print(f"  Panašumas: {r['panasumas']:.3f}   Balas: {r['balas']}\n")
    for kodas, grupe in zip("DPKN", ["Tiesioginiai", "Perfrazuoti", "Su klaidomis", "Neatsakomi"]):
        balai = [r["balas"] for r in rezultatai if r["id"].startswith(kodas)]
        print(f"{grupe}: {sum(balai)}/{len(balai)}")
    print(f"Iš viso: {sum(r['balas'] for r in rezultatai)}/{len(rezultatai)}")
