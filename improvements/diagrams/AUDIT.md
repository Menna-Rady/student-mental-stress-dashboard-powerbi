# Diagram audit and redraw record

The old Mermaid files were checked against `NOTATION-CHECKLIST.md`. They were not acceptable course-notation diagrams. The old `.mmd` files were removed; each replacement has an editable `.drawio` source, a rendered `.svg` and a rendered `.png`.

| Diagram | What was wrong before | Redraw |
| --- | --- | --- |
| DFD Context (new) | No context diagram existed. The old `dfd-level-0.mmd` was actually a context-like flowchart: one unnumbered `SYS` process, no process number `0`, entities not placed in corners, and flows named with verbs (`design and checks`) instead of noun data flows. | Added a true context diagram: one process `0`, three corner entities, four noun-labelled flows, no data stores. |
| DFD Level 0 | The old file was a context diagram, not Level 0. It had no `1.0`, `2.0`, ... processes, no `D1`/`D2` stores, no decomposition, and did not repeat the context entity/flow names. | Rebuilt with processes `1.0`-`4.0`, stores `D1`-`D3`, same entity names and the same four boundary flow names as the context diagram. |
| DFD Level 1 | The old file was a single linear chain `P1`-`P5`, not a decomposition of one parent. Several arrows had no data-flow label. Stores were cylinders, not open-ended ID-box stores. It had a conflicting two-way `D3 <-> P5` pair and no balance count. | Decomposed process `2.0` into `2.1`-`2.5`. All flows are labelled; stores use the open-ended ID-box symbol; balance is recorded below. |
| Use Case | Actors were circles, use cases were rounded rectangles, and the diagram was a sequential flowchart. It had no system boundary, no `<<include>>`/`<<extend>>`, no actor generalization and no ovals. | Redrawn with UML actors outside a labelled boundary, oval use cases inside, solid associations, dashed `<<include>>`/`<<extend>>` arrows and actor generalization. |
| Class | The old diagram showed two plain associations only. It had no multiplicities, no generalization, aggregation or composition, no filled/hollow diamonds or hollow triangle, and attributes were written `+int student_sk` rather than `student_sk: int`. | Redrawn with three compartments, `+`/`-` visibility, `name: type` attributes, methods with return types, labelled associations with multiplicities at both ends, a hollow triangle, a hollow diamond and a filled diamond. |
| Activity | The old file was a flowchart. It had no swimlanes, no filled start circle, no bullseye final node, no fork/join bars, and guard labels were plain `Yes`/`No`. | Redrawn as a four-lane activity diagram with start/end nodes, rounded actions, a decision diamond with `[Yes]`/`[No]` guards, and thick fork/join bars. |
| ERD | The old Mermaid ERD showed only a subset of columns from the schema and no cardinality note; it did not visibly tie every FK to its dimension table. | Redrawn from `normalized_schema.sql` with all five dimensions, all `student_response` columns, PK/FK markers and `1` / `0..*` cardinality at both ends. No direct identifier column. |
| Star Schema | The old Mermaid ERD did not put one fact table in the centre, did not state the grain in the diagram, and did not show measures or the "All" member idea from the explanation. | Redrawn with `FACT_SURVEY_AGGREGATE` in the centre, six dimensions around it, PK/FK markers, `1` / `0..*` cardinality, and a grain/measure note tied to the published aggregate CSV. |

## DFD balance and rule counts

| Check | Context | Level 0 | Level 1 |
| --- | --- | --- | --- |
| Boundary inputs | 2 | 2 | 2 |
| Boundary outputs | 2 | 2 | 2 |
| Parent/child focus | Process `0` | Whole system: 2 in / 2 out; process `2.0`: 2 in / 2 out | Decomposition of `2.0`: 2 in / 2 out |

Names used for the balanced boundary flows:

- Inputs: `Survey answers`, `Validation rules`.
- Outputs: `Dashboard insights`, `Aggregate extracts`.
- Process `2.0` inputs: `Response file`, `Validation rules`.
- Process `2.0` outputs: `Aggregate groups`, `Test results`.

Structural verification of the three DFD `.drawio` sources:

- `0` entity-to-entity flows.
- `0` data-store-to-data-store flows.
- `0` data-store-to-entity flows.
- `0` crossing flows (checked from source/target centres and waypoints; flows sharing a node are not counted as crossings).
- Every process has at least one input and one output.
- Every symbol name is unique within its diagram.

## Render verification

Each PNG was re-opened and OCR-checked; each SVG was parsed and its rendered text checked against the checklist. OCR is sensitive to small symbols, so symbol-level checks were made from the editable `.drawio` sources. The first export dropped the literal angle brackets in `<<include>>` / `<<extend>>` because the labels were parsed as HTML; the source was corrected to emit escaped entities and both diagrams were re-exported. All eight final SVG text checks pass.

Final structural checks pass for all eight diagrams:

- Class: 8 classes, each with three contiguous compartments; `+`/`-` visibility, `name: type` attributes and methods with return types.
- Use case: 4 actors outside the boundary, 6 oval use cases inside it, dashed `<<include>>`/`<<extend>>` arrows and 2 actor generalizations.
- Activity: 4 swimlanes, start/end nodes, decision diamond with `[Yes]`/`[No]` guards, and fork/join bars.
- ERD: all 6 tables and all 20 `student_response` columns from `normalized_schema.sql`, with PK/FK markers.
- Star schema: 1 central fact table, 6 surrounding dimensions, PK/FK markers and the grain statement.
- Privacy: no direct identifier string in any diagram asset; only `student_sk` is used as the surrogate key.
