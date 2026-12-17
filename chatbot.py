"""Universiteto bibliotekos DUK paieška pagal TF-IDF ir kosinusinį panašumą."""

import json
import math
import re
from collections import Counter
from pathlib import Path

SLENKSTIS = 0.30
NEZINAU = "Šiuose bibliotekos DUK atsakymo neradau. Pabandykite paklausti kitaip."
DUK = json.loads(Path(__file__).with_name("faq.json").read_text(encoding="utf-8"))
PRALEISTI = set("kas kur kada kaip kiek kokia koks kokio kokios kuriuo galiu galima "
                "reikia yra biblioteka bibliotekos bibliotekoje".split())


def trigramos(tekstas):
    """Suskaičiuoja žodžių viduje pasikartojančias trijų simbolių sekas."""
    tekstas = tekstas.lower().replace("wi-fi", "wifi").translate(str.maketrans("ąčęėįšųūž", "aceeisuuz"))
    dazniai = Counter()
    for zodis in re.findall(r"[a-z0-9]+", tekstas):
        if zodis not in PRALEISTI:
            for i in range(len(zodis) - 2):
                dazniai[zodis[i:i+3]] += 1
    return dazniai


# Kiekviena DUK formuluotė yra atskiras dokumentas. Bandymo duomenų čia nėra.
dokumentai = [(trigramos(k), tema) for tema in DUK for k in tema["klausimai"]]
df = Counter(t for dazniai, _ in dokumentai for t in dazniai)


def tf_idf(dazniai):
    svoriai = {}
    for t, tf in dazniai.items():
        idf = 1 + math.log((1 + len(dokumentai)) / (1 + df[t]))
        svoriai[t] = tf * idf
    # Padalijus iš vektoriaus ilgio, kosinusui pakanka skaliarinės sandaugos.
    ilgis = math.sqrt(sum(x * x for x in svoriai.values()))
    return {t: x / ilgis for t, x in svoriai.items()}


indeksas = [(tf_idf(dazniai), tema) for dazniai, tema in dokumentai]


def atsakyti(klausimas):
    uzklausa = tf_idf(trigramos(klausimas))
    geriausias = 0.0
    atsakymas = NEZINAU
    for vektorius, tema in indeksas:
        panasumas = sum(x * uzklausa.get(t, 0) for t, x in vektorius.items())
        if panasumas > geriausias:
            geriausias = panasumas
            atsakymas = tema["atsakymas"]
    if geriausias < SLENKSTIS:
        atsakymas = NEZINAU
    return atsakymas, geriausias


if __name__ == "__main__":
    print("Universiteto bibliotekos DUK (mokomasis pavyzdys)")
    print("Pavyzdys – kiek kainuoja spausdinimas? Baigti – įrašykite „exit“.")
    while True:
        try:
            klausimas = input("\nJūs > ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if klausimas.lower() in ("exit", "baigti"):
            break
        if klausimas:
            atsakymas, _ = atsakyti(klausimas)
            print("Biblioteka >", atsakymas)

