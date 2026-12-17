# Universiteto bibliotekos DUK

Konsolinis pokalbių robotas lietuvių kalba. Jis atsako į klausimus apie bibliotekos darbo laiką, skolinimą, termino pratęsimą, registraciją, kambarius, spausdinimą, knygų grąžinimą ir belaidį internetą.

**Duomenų šaltinis** – šiam projektui sukurtos išgalvoto universiteto bibliotekos taisyklės. Faile [faq.json](faq.json) yra 8 atsakymai ir 29 klausimų formuluotės. Tikrų skaitytojų duomenų nėra.

## Paleidimas

Reikia „Python 3“ (išbandyta su 3.10.5). Programa naudoja tik standartinę biblioteką ir veikia be interneto. Projekto aplanke atidarykite terminalą ir paleiskite šią komandą.

```bash
python chatbot.py
```

Įveskite po vieną klausimą. Pokalbiui užbaigti įrašykite `exit` arba `baigti`. Jei „Windows“ neatpažįsta komandos `python`, naudokite `py`.

## Penki klausimai demonstracijai

| Klausimas | Atsakymo esmė |
| --- | --- |
| Kada dirba biblioteka? | I–V 8–20 val., VI 10–16 val., VII nedirba. |
| Kiek laiko galiu laikyti knygą? | 21 dieną. |
| Kaip pratęsti knygos skolinimą? | Paskyroje vieną kartą 14 dienų, jei knygos niekas nerezervavo. |
| Kaip tapti skaitytoju? | Pirmo aukšto aptarnavimo skyriuje pateikti studento pažymėjimą. |
| Kur užsisakyti patalpą komandai? | Svetainės skiltyje „Erdvės“, iki 2 valandų. |

Pabandykite ir „Kas laimėjo Euroviziją?“ – programa turėtų pranešti, kad atsakymo nerado.

## Kaip veikia paieška

1. [chatbot.py](chatbot.py) paverčia raides mažosiomis, pašalina diakritinius ženklus ir praleidžia dažnus bendrus žodžius. Likusius žodžius padalija į trijų simbolių sekas. Iš „knyga“ gaunama „kny“, „nyg“, „yga“. Suklydus vienoje vietoje, kitos sekos gali sutapti.
2. Kiekvienai DUK formuluotei skaičiuojamas TF-IDF vektorius. TF rodo, kiek kartų seka pasirodo klausime. Retos sekos įgyja didesnį svorį pagal formulę `IDF = 1 + ln((1 + N) / (1 + df))`. Čia N yra DUK formuluočių skaičius, o df rodo, keliose iš jų yra ši seka.
3. Programa taip pat apdoroja įvestą klausimą. Kiekvieną netuščią vektorių padalija iš jo ilgio ir skaičiuoja skaliarinę sandaugą. Taip gaunamas kosinusinis panašumas.
4. Jei didžiausias panašumas yra bent **0,30**, programa pateikia atitinkamą DUK atsakymą. Kai panašumas mažesnis, ji atsisako atsakyti. Tai pasirinkta prototipo riba. Ją didinant galima atmesti daugiau nesusijusių klausimų, bet ir prarasti tinkamų atitikmenų.

## 20 klausimų bandymas

```bash
python bandymas.py
```

[bandymas.json](bandymas.json) saugomi atskiri bandymo klausimai ir prieš bandymą užrašyti laukiami atsakymai. Paieškos indeksas sudaromas tik iš `faq.json`. Kadangi atsakymai fiksuoti, [bandymas.py](bandymas.py) skiria 1 balą, kai grąžintas tekstas tiksliai sutampa su laukiamu. Neatsakomiems klausimams laukiamas atsisakymas.

| Grupė | Teisingai |
| --- | ---: |
| Tiesioginiai | 5/5 |
| Perfrazuoti | 5/5 |
| Su rašybos klaidomis | 5/5 |
| Neatsakomi | 3/5 |
| **Iš viso** | **18/20** |

- **N1**. Klausime apie kambario užimtumą rytoj sutapo žodžiai „grupinio darbo kambarys“ (0,454). Programa pateikė rezervavimo tvarką, nors neturi užimtumo duomenų.
- **N3**. Žodis „skaitytojo“ susiejo klausimą apie pamesto bilieto kainą su registracija (0,326). DUK bilieto kainos nėra.

Vien pakėlus slenkstį virš 0,454 būtų prarastas ir teisingas K1 atsakymas (0,328). Galimas patobulinimas – pridėti atskirą neatpažįstamų užklausų grupę su naujais pavyzdžiais apie užimtumą ir nenurodytus mokesčius. Abi versijas reikėtų palyginti su naujais klausimais ir patikrinti, kiek kartų jos nepagrįstai atsako arba atmeta žinomą klausimą.
