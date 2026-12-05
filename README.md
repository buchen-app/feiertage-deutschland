# Feiertage und Brückentage in Deutschland 2026 bis 2030

Alle gesetzlichen Feiertage der 16 Bundesländer als **JSON**, **CSV** und **Kalender-Abo (ICS)**, dazu die
**Brückentage** mit Urlaubstipps je Bundesland. Kostenlos, ohne Anmeldung, frei nutzbar.

Gepflegt von [buchen.app](https://buchen.app), der Online-Terminbuchung für kleine Betriebe. Dieselben Daten
stecken in unseren Werkzeugen [Brückentage 2027](https://buchen.app/werkzeuge/brueckentage) und
[Urlaubsplaner](https://buchen.app/werkzeuge/urlaubsplaner).

## Kalender abonnieren

Abonnierte Kalender aktualisieren sich selbst. Link kopieren und in Google Kalender unter „Weitere Kalender“
→ „Per URL“ einfügen, in Outlook unter „Kalender hinzufügen“ → „Aus dem Internet“, auf dem iPhone unter
„Einstellungen“ → „Kalender“ → „Accounts“ → „Kalenderabo hinzufügen“.

| Bundesland | Kalender-Abo |
|---|---|
| Baden-Württemberg | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/bw.ics` |
| Bayern | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/by.ics` |
| Berlin | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/be.ics` |
| Brandenburg | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/bb.ics` |
| Bremen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/hb.ics` |
| Hamburg | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/hh.ics` |
| Hessen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/he.ics` |
| Mecklenburg-Vorpommern | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/mv.ics` |
| Niedersachsen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/ni.ics` |
| Nordrhein-Westfalen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/nw.ics` |
| Rheinland-Pfalz | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/rp.ics` |
| Saarland | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/sl.ics` |
| Sachsen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/sn.ics` |
| Sachsen-Anhalt | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/st.ics` |
| Schleswig-Holstein | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/sh.ics` |
| Thüringen | `https://raw.githubusercontent.com/buchen-app/feiertage-deutschland/main/ics/th.ics` |

## Dateien

| Ordner | Inhalt |
|---|---|
| `json/2027.json` | Feiertage eines Jahres: bundesweite Liste und je Bundesland mit Datum, Wochentag, Name und `bundesweit` |
| `csv/feiertage-2026-2030.csv` | Alle Jahre in einer Tabelle, Trennzeichen Semikolon, UTF-8, öffnet direkt in Excel |
| `ics/by.ics` | Kalender je Bundesland, alle Jahre, ganztägige Termine, als „frei“ markiert |
| `brueckentage/2027.json` | Urlaubstipps je Bundesland, siehe unten |
| `erzeugen.py` | Das Skript, das alles erzeugt. Nur Python-Standardbibliothek |

### Beispiel JSON (Feiertage)

```json
{
  "datum": "2027-05-27",
  "wochentag": "Do",
  "name": "Fronleichnam",
  "bundesweit": false
}
```

### Beispiel JSON (Brückentage)

Je Anlass eine kurze Option (meist 1 Urlaubstag) und, wo es sich lohnt, eine lange:

```json
{
  "anlass": "Christi Himmelfahrt",
  "datum": "2027-05-06",
  "optionen": [
    { "urlaub": ["2027-05-07"], "von": "2027-05-06", "bis": "2027-05-09", "frei": 4 },
    { "urlaub": ["2027-05-03", "2027-05-04", "2027-05-05", "2027-05-07"], "von": "2027-05-01", "bis": "2027-05-09", "frei": 9 }
  ]
}
```

`urlaub` sind die Tage, die Sie freinehmen. `von` bis `bis` ist der freie Block mit Wochenende und Feiertag,
`frei` dessen Länge in Tagen. Ein Tipp erscheint nur, wenn der Block mindestens 4 Tage und mehr als doppelt so
lang ist wie der Urlaub.

## Was enthalten ist

- **Bundesweit:** Neujahr, Karfreitag, Ostermontag, Tag der Arbeit, Christi Himmelfahrt, Pfingstmontag, Tag der
  Deutschen Einheit, 1. und 2. Weihnachtstag.
- **Regional:** Heilige Drei Könige (BW, BY, ST), Internationaler Frauentag (BE, MV), Fronleichnam (BW, BY, HE,
  NW, RP, SL), Mariä Himmelfahrt (BY, SL), Weltkindertag (TH), Reformationstag (BB, HB, HH, MV, NI, SN, ST, SH,
  TH), Allerheiligen (BW, BY, NW, RP, SL), Buß- und Bettag (SN).

**Nicht enthalten:** Feiertage, die nur in einzelnen Gemeinden gelten. Dazu gehören das Augsburger Friedensfest
(8. August), Fronleichnam in einigen Gemeinden in Sachsen und Thüringen und Mariä Himmelfahrt in den bayerischen
Gemeinden mit überwiegend evangelischer Bevölkerung. Ostersonntag und Pfingstsonntag fallen immer auf einen Sonntag
und sind nicht aufgeführt. Heiligabend und Silvester sind keine gesetzlichen Feiertage.

Die Angaben sind sorgfältig geprüft, aber ohne Gewähr. Maßgeblich sind die Feiertagsgesetze der Länder. Fehler
bitte als Issue melden.

## Selbst erzeugen

```
python erzeugen.py 2026 2035
```

## Lizenz

- Daten (`json/`, `csv/`, `ics/`, `brueckentage/`): [CC BY 4.0](LICENSE-DATEN). Frei nutzbar, auch kommerziell,
  mit Quellenangabe „Feiertage: buchen.app“ und Link auf https://buchen.app.
- Skript `erzeugen.py`: [MIT](LICENSE).

---

## English

Public holidays and bridge days for all 16 German states, 2026 to 2030, as JSON, CSV and iCal feeds. Free to use
under CC BY 4.0 (data) and MIT (script). Maintained by [buchen.app](https://buchen.app), online appointment
booking for small businesses.
