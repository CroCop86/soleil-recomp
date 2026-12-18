## Soleil Recomp 1.2-soleil

Auf Grundlage von [Crusader of Centy Recomp 1.2](https://github.com/OriginalSwayze/crusader-of-centy-recomp) von OriginalSwayze.

### Behoben
- **Erfolge und Statistiken zählen keine Gegner mehr, die du nie besiegt hast.** Beim Verlassen eines Gebiets
  zählten alle Gegner darin als besiegt. Dadurch konnten Erfolge wie „Giant Slayer“ ohne Kampf freigeschaltet werden,
  und auf der Oberwelt erschienen Schadenszahlen. Jetzt zählt das Verlassen eines Gebiets nichts mehr. Was schon so
  erreicht wurde, bleibt erhalten.
- **Widescreen: Spieler und Gegenstände am Bildrand werden gezeichnet.** Ein Teil des Zeichencodes hörte noch an der
  alten Bildbreite auf. Deshalb verschwanden Dinge nahe am linken oder rechten Rand, in Räumen ohne Scrollen auch der
  Spieler. Jetzt wird die ganze 16:9- oder 16:10-Ansicht abgedeckt, in allen sechs Fassungen. Für die japanische und
  koreanische Fassung ist hier zusätzlich ein Fix drin, der in Crusader of Centy Recomp 1.2 noch fehlt.
- **Widescreen: Die Oberwelt-Karte bleibt 4:3.** Die Karte ist für eine breitere Ansicht zu klein, ihre andere Seite
  schaute deshalb am Rand herein.

Mit Widescreen aus läuft das Spiel weiterhin genau wie das Original.

Das Update behält Einstellungen, Spielstände und Save States.

*Crusader of Centy Recomp 1.2's fixes for Soleil Recomp: enemies left behind no longer count as defeated, widescreen
draws everything near the screen edges (in all six versions, including a Japanese/Korean fix not in upstream 1.2),
and the overworld map stays 4:3.*
