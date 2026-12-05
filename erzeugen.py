"""Erzeugt Feiertage und Brueckentage fuer alle 16 Bundeslaender als JSON, CSV und ICS.

Aufruf: python erzeugen.py [von] [bis]   (Standard: 2026 bis 2030)
Keine Abhaengigkeiten ausser der Python-Standardbibliothek.
"""

import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

LAENDER = {
    'BW': 'Baden-Württemberg', 'BY': 'Bayern', 'BE': 'Berlin', 'BB': 'Brandenburg', 'HB': 'Bremen',
    'HH': 'Hamburg', 'HE': 'Hessen', 'MV': 'Mecklenburg-Vorpommern', 'NI': 'Niedersachsen',
    'NW': 'Nordrhein-Westfalen', 'RP': 'Rheinland-Pfalz', 'SL': 'Saarland', 'SN': 'Sachsen',
    'ST': 'Sachsen-Anhalt', 'SH': 'Schleswig-Holstein', 'TH': 'Thüringen',
}

MAX_URLAUB = 4
ANLASS = {'Karfreitag': 'Ostern', 'Ostermontag': 'Ostern', 'Pfingstmontag': 'Pfingsten'}
WOCHENTAGE = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']


def ostersonntag(jahr: int) -> date:
    """Gregorianischer Ostersonntag (Algorithmus nach Meeus/Jones/Butcher)."""
    a = jahr % 19
    b, c = divmod(jahr, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    monat, tag = divmod(h + l - 7 * m + 114, 31)
    return date(jahr, monat, tag + 1)


def feiertage(jahr: int, land: str | None = None) -> dict[date, str]:
    """Gesetzliche Feiertage. land=None: nur die bundesweiten."""
    ostern = ostersonntag(jahr)
    b = lambda tage: ostern + timedelta(days=tage)  # noqa: E731

    liste = {
        date(jahr, 1, 1): 'Neujahr',
        b(-2): 'Karfreitag',
        b(1): 'Ostermontag',
        date(jahr, 5, 1): 'Tag der Arbeit',
        b(39): 'Christi Himmelfahrt',
        b(50): 'Pfingstmontag',
        date(jahr, 10, 3): 'Tag der Deutschen Einheit',
        date(jahr, 12, 25): '1. Weihnachtstag',
        date(jahr, 12, 26): '2. Weihnachtstag',
    }

    if land is None:
        return dict(sorted(liste.items()))

    # Buss- und Bettag: der Mittwoch vor dem 23. November.
    tag23 = date(jahr, 11, 23)
    buss = tag23 - timedelta(days=(tag23.weekday() - 2) % 7 or 7)

    regional = [
        (date(jahr, 1, 6), 'Heilige Drei Könige', {'BW', 'BY', 'ST'}),
        (date(jahr, 3, 8), 'Internationaler Frauentag', {'BE', 'MV'}),
        (b(60), 'Fronleichnam', {'BW', 'BY', 'HE', 'NW', 'RP', 'SL'}),
        (date(jahr, 8, 15), 'Mariä Himmelfahrt', {'BY', 'SL'}),
        (date(jahr, 9, 20), 'Weltkindertag', {'TH'}),
        (date(jahr, 10, 31), 'Reformationstag', {'BB', 'HB', 'HH', 'MV', 'NI', 'SN', 'ST', 'SH', 'TH'}),
        (date(jahr, 11, 1), 'Allerheiligen', {'BW', 'BY', 'NW', 'RP', 'SL'}),
        (buss, 'Buß- und Bettag', {'SN'}),
    ]

    for datum, name, laender in regional:
        if land in laender:
            liste[datum] = name

    return dict(sorted(liste.items()))


def brueckentage(jahr: int, land: str | None) -> list[dict]:
    """Urlaubstipps: wenige Urlaubstage, die mit Feiertag und Wochenende einen langen freien Block ergeben."""
    fei = {**feiertage(jahr, land), **feiertage(jahr + 1, land)}
    tage = []
    d = date(jahr, 1, 1)
    while d < date(jahr + 1, 1, 15):
        tage.append((d, d.weekday() >= 5 or d in fei))
        d += timedelta(days=1)

    # Feiertage an Werktagen dieses Jahres, nah beieinander liegende bilden einen Anlass.
    anlass: dict[date, int] = {}
    gruppe, vorher = -1, None
    for datum in sorted(fei):
        if datum.year != jahr or datum.weekday() >= 5:
            continue
        if vorher is None or (datum - vorher).days > 6:
            gruppe += 1
        anlass[datum] = gruppe
        vorher = datum

    werktage = [i for i, (_, frei) in enumerate(tage) if not frei]
    n = len(tage)
    beste: dict[int, dict[int, dict]] = {}

    for p, erster in enumerate(werktage):
        for k in range(1, MAX_URLAUB + 1):
            if p + k - 1 >= len(werktage):
                break
            letzter = werktage[p + k - 1]
            l, r = erster, letzter
            while l > 0 and tage[l - 1][1]:
                l -= 1
            while r < n - 1 and tage[r + 1][1]:
                r += 1
            frei = r - l + 1
            gruppen = {anlass[tage[i][0]] for i in range(l, r + 1) if tage[i][0] in anlass}
            if len(gruppen) != 1 or frei < 4 or frei < 2.25 * k:
                continue
            g = next(iter(gruppen))
            if k not in beste.get(g, {}) or beste[g][k]['frei'] < frei:
                beste.setdefault(g, {})[k] = {
                    'urlaub': [tage[w][0].isoformat() for w in werktage[p:p + k]],
                    'von': tage[l][0].isoformat(),
                    'bis': tage[r][0].isoformat(),
                    'frei': frei,
                }

    tipps = []
    for g, optionen in beste.items():
        optionen = dict(sorted(optionen.items()))
        kurz = next(iter(optionen.values()))
        lang = None
        for k, o in optionen.items():
            if k > len(kurz['urlaub']) and o['frei'] >= kurz['frei'] + 3 and (lang is None or o['frei'] > lang['frei']):
                lang = o
        daten = sorted(d for d, x in anlass.items() if x == g)
        namen = list(dict.fromkeys(ANLASS.get(fei[d], fei[d]) for d in daten))
        tipps.append({'anlass': ' und '.join(namen), 'datum': daten[0].isoformat(), 'optionen': [kurz, lang] if lang else [kurz]})

    return sorted(tipps, key=lambda t: t['datum'])


def ics(land: str, jahre: range) -> str:
    zeilen = [
        'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//buchen.app//Feiertage Deutschland//DE', 'CALSCALE:GREGORIAN',
        'METHOD:PUBLISH', f'X-WR-CALNAME:Feiertage {LAENDER[land]}', 'X-WR-TIMEZONE:Europe/Berlin',
    ]
    for jahr in jahre:
        for datum, name in feiertage(jahr, land).items():
            zeilen += [
                'BEGIN:VEVENT',
                f'UID:{datum:%Y%m%d}-{land.lower()}@feiertage.buchen.app',
                'DTSTAMP:20261206T000000Z',
                f'DTSTART;VALUE=DATE:{datum:%Y%m%d}',
                f'DTEND;VALUE=DATE:{datum + timedelta(days=1):%Y%m%d}',
                f'SUMMARY:{name}',
                'TRANSP:TRANSPARENT',
                'END:VEVENT',
            ]
    zeilen.append('END:VCALENDAR')
    return '\r\n'.join(zeilen) + '\r\n'


def main() -> None:
    von = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    bis = int(sys.argv[2]) if len(sys.argv) > 2 else 2030
    jahre = range(von, bis + 1)
    basis = Path(__file__).parent
    for ordner in ('json', 'csv', 'ics', 'brueckentage'):
        (basis / ordner).mkdir(exist_ok=True)

    zeilen = []
    for jahr in jahre:
        bundesweit = feiertage(jahr)
        daten = {'jahr': jahr, 'bundesweit': [{'datum': d.isoformat(), 'name': n} for d, n in bundesweit.items()], 'laender': {}}
        bruecken = {'jahr': jahr, 'laender': {}}
        for land in LAENDER:
            fl = feiertage(jahr, land)
            daten['laender'][land] = [
                {'datum': d.isoformat(), 'wochentag': WOCHENTAGE[d.weekday()], 'name': n, 'bundesweit': d in bundesweit}
                for d, n in fl.items()
            ]
            bruecken['laender'][land] = brueckentage(jahr, land)
            for d, n in fl.items():
                zeilen.append([jahr, d.isoformat(), WOCHENTAGE[d.weekday()], n, land, LAENDER[land], 'ja' if d in bundesweit else 'nein'])
        (basis / 'json' / f'{jahr}.json').write_text(json.dumps(daten, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        (basis / 'brueckentage' / f'{jahr}.json').write_text(json.dumps(bruecken, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    with open(basis / 'csv' / f'feiertage-{von}-{bis}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['jahr', 'datum', 'wochentag', 'name', 'land', 'bundesland', 'bundesweit'])
        w.writerows(zeilen)

    for land in LAENDER:
        (basis / 'ics' / f'{land.lower()}.ics').write_bytes(ics(land, jahre).encode('utf-8'))

    print(f'Fertig: {len(jahre)} Jahre, {len(LAENDER)} Bundesländer, {len(zeilen)} Feiertage.')


if __name__ == '__main__':
    main()
