# Agent instructions

This is a concept and design repository for **Tow-Glide**: public-access aerospace and autonomous towing. Separate propulsion from the payload aircraft. A reusable electric tug supplies take-off and climb energy; the towed aircraft releases and continues independently. The tug returns and is reused.

It is not an application codebase.

Read [README.md](README.md) and [md/README.md](md/README.md) before editing. Do not restate the full idea tree in this file.

## Layout

| Path | Put here | Do not put here |
| --- | --- | --- |
| `md/` | Concept notes, grouped in folders that match the idea-tree arc | Spreadsheets, PDFs, CAD, models, photos, data, images |
| `docs/` | Non-markdown project files (drawings, photos, CAD, data, sheets). Keep the folder README as a pointer only. | Concept prose or a second copy of the `md/` tree |
| repo root | `README.md`, `AGENTS.md` only | Idea notes, binaries, generated assets |

- `md/` is the source of truth for the idea.
- `docs/` is the source of truth for supporting artefacts.
- If a file could reasonably be either, prefer `docs/` for anything that is not written argument.
- New non-md work goes in a named folder under `docs/`. Do not dump files on `docs/` itself.
- If you move a file, update every link that pointed at the old path.

Canon lives in `md/`. Start at `md/README.md`.

## Principles that do not move

Do not rewrite these away to make a later idea easier.

- The human in an occupied towed aircraft retains aircraft control.
- The glider’s tow release is independent and mechanical. It must not depend on tug software, a tug radio command, tug electrical power, or a working data link.
- Accessibility does not create a shortcut around training, competency, or safety standards.
- Scale is earned. Do not skip a rung on the [development ladder](md/05-scale/12-technology-development-ladder.md) because a demo looks good.
- Cargo gliders, skydiving carriers and long-distance electric aircraft are applications of the same tug idea, not reasons to drop sport-gliding safety rules.

## Canonical RC demonstrator (do not invent replacements)

If a number must change, update every note that cites it in the same edit.

| Item | Value |
| --- | --- |
| Wingspan | ~1.2 m |
| Airframe | EPP / EPO foam, carbon reinforcement |
| Mass | ~350–470 g |
| Propulsion | **None** |
| Battery | 2S ~850 mAh LiPo + BEC / regulator |
| Servos | 5 micro (4 flight + 1 release) |
| Video | 5.8 GHz analog VTX, independent of the control link |
| Prototype BOM | ~A$200–300 (parts, not the sticker) |
| Hero street price | **A$379** PNP-FPV, inc GST (working target) |

Keep the `~` on ranges. Do not promote them to false precision. If the prototype BOM drifts above A$300, simplify before adding capability.

Do not treat promotional drawing dimensions as spec. Sheets in `docs/blueprints/` show a 780 mm fuselage and 280 mm tail so the three-view can be drawn. Those two numbers are not locked.

The first tug is a conventional multirotor with excess thrust. It is the wrong long-term tug and the right first tug.

The first commercial product is the drone-towed FPV glider sold to people who already own a drone. Lead SKU is PNP-FPV. Do not put analog goggles in version one.

## Writing in `md/`

- One idea per file. `md/README.md` is an index and the arc, not a paste of the children.
- Keep the numbered order: `01-core-vision` → `14-long-term-platform-vision`. The FPV glider venue is commercial pathway 13C, not a peer of the platform vision.
- Put each note in the `md/` folder that matches its place in the arc. Do not invent a second taxonomy.
- When nested bullets are distinct ideas (applications, not aims or process steps), give each its own file in a folder named after the parent note.
- Prefer editing an existing note over adding a parallel file.
- New files must be linked from `md/README.md` and from the tree in the root README.
- End notes with a **Next** (or **Back**) link so the tree stays walkable.
- Use tables for numeric comparisons. Use plain-text flow diagrams, not decorative graphics.
- Match existing spelling and terms: *aerotow*, *tug*, *towed aircraft*, *Glider Pilot Certificate*, *A$* .
- Do not add unrelated TBD sections, marketing copy, or a second competing outline.

## Working in `docs/`

- Use descriptive filenames. Do not silently rename a `md/` note to match an artefact.
- When a note depends on a file in `docs/`, link it explicitly from that note. Do not inline the artefact into `md/`.
- Current artefacts: `docs/proposals/` (investment proposal), `docs/blueprints/` (promotional A3 sheets). Rebuild from the `src/` or `build_*.py` scripts; do not hand-edit the PDFs.
- The proposal’s A$350,000 raise and 18-month sales case are an illustrative working model, not a forecast. Do not promote them to fact in `md/`.

## Scope

Do not invent regulatory approval, performance, cost, or flight-test claims beyond what `md/` already states. Skydiving and occupied autonomous aerotow stay long-term. If new analysis belongs in the tree, add it as a dated, sourced note and say what is assumed.
