# Notation checklist

Sources read in `D:\LECTURES\SAD\SECTION\SLIDES`: `Class-diagram-Part Two.pdf`, `DFD.pdf`, `Section 1.pdf`, `Section 2 .pdf`, `Section 3.pdf`, `Section1 - Final.pptx`. Text extraction was checked against rendered-page OCR where figures were not in the text layer.

## DFD

- External entity: rectangle. Process: rounded rectangle with a number header and a verb name (for example `1.0 Make Order`). Data store: open-ended rectangle with an ID box (`D1 | Customer Orders`) and a noun name. Data flow: labelled arrow with a noun label (`Order Info`, `Invoice`). (`DFD.pdf` pp. 5-8; `Section 1.pdf` p. 14; figure OCR.)
- Naming and rules: verb/noun naming; no intersection between data flows; unique name for each symbol; every process has at least one input and one output. (`Section 1.pdf` p. 16.)
- Semantic errors: repeated symbol names; conflicting outputs from one process. (`Section 1.pdf` p. 19.)
- Allowed flow pairs: process-process, process-entity, process-data store. Forbidden: entity-entity, data store-data store, data store-entity. (`Section 1.pdf` p. 20; `DFD.pdf` cases.)
- Context diagram: one process numbered `0`, no data stores, process in the middle, entities in the corners, all major flows labelled. (`DFD.pdf` p. 5; `Section 2 .pdf` p. 3.)
- Level 0: major processes numbered `1.0`, `2.0`, ... plus data stores `D1`, `D2`, ...; entity and flow names must be the same as in the context diagram. (`DFD.pdf` p. 6; `Section 3.pdf` p. 9.)
- Level 1: decompose one Level-0 process into `1.1`, `1.2`, ... (or `4.1`, `4.2` for process `4.0`). (`DFD.pdf` pp. 7-8.)
- Balanced: the inputs and outputs of a parent process must equal the inputs and outputs of its child diagram; the slides count them explicitly. (`DFD.pdf` pp. 10-12.)

## Class diagram

- Class box has three compartments: name, attributes, methods. Visibility: `+` public, `-` private, `#` protected. Attributes are `name: type`; methods have parentheses and a return type. (`Class-diagram-Part Two.pdf` pp. 10-12.)
- Relationship kinds shown: association, generalization, aggregation, composition, dependency, realization. (`Class-diagram-Part Two.pdf` p. 3.)
- Association is a plain labelled line. Generalization uses a hollow triangle at the parent. Aggregation uses a hollow diamond at the whole. Composition uses a filled diamond at the whole. (`Class-diagram-Part Two.pdf` pp. 3-9.)
- Multiplicity is shown at both ends (`1`, `0..*`, `1..*`, `6..12`, `0..1`). The course examples include Order / OrderDetail / Item / Payment, Course / teacher / Student and the hockey league case. (`Class-diagram-Part Two.pdf` pp. 12, 15, 17.)

## Use case, activity, ERD, star schema

- Use case: actors outside the system boundary, use-case ovals inside it, solid actor-use-case association, dashed `<<include>>` and `<<extend>>` arrows, and actor generalization where useful. The slides state that include happens every time and extend sometimes. (`Section1 - Final.pptx` slides 6, 13-30.)
- Activity: filled circle for the initial node, rounded rectangle for an action, diamond for decision or merge, arrow for control flow, bullseye for the final node, and guard labels such as `[valid]` / `[invalid]`. (`Section1 - Final.pptx` slide 7.)
- Activity swimlanes, fork and join bars are standard UML 2 activity notation; no dedicated course slide for them was found in this folder, so UML 2 is used.
- ERD: entities, attributes, primary keys, foreign keys and cardinality. No dedicated ERD notation slide was found beyond listing ERD as a structured analysis model (`Section 1.pdf` pp. 9-11), so standard ERD notation is used, consistent with `../database/normalized_schema.sql`.
- Star schema: no course slide was found; standard warehouse notation is used — one fact table in the centre, dimensions around it, keys marked PK/FK and the grain stated.

## Project-specific rule

Use `student_sk` where a surrogate key is needed. Never publish a direct identifier or individual rows. These diagrams describe a proposed design, not the original PBIX.
