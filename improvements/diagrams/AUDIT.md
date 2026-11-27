# Diagram audit

All eight diagrams are exported from [`All-Diagrams.drawio`](All-Diagrams.drawio), in page order: DFD-Context, DFD-Level0, DFD-Level1, UseCase, ClassDiagram, Activity, ERD, StarSchema. Matching single-page `.drawio` files sit beside the master source; each page has a PNG and SVG render.

## DFD balance

| Check | Context | Level 0 | Level 1 |
| --- | --- | --- | --- |
| Boundary inputs | 2 | 2 | 2 |
| Boundary outputs | 2 | 2 | 2 |

Process `2.0` in Level 0 and its Level 1 decomposition also have **2 inputs / 2 outputs**.

## Export checks

- PNGs exported at 1800 px wide with a 20 px border; content is not cropped.
- All labels, connectors and arrowheads from the sources are present in the renders.
- No direct identifier or individual rows appear in any diagram asset. Notation rules are in [`NOTATION-CHECKLIST.md`](NOTATION-CHECKLIST.md).
