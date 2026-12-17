# ID-preserving language skill audit — Mandarin deck

This review branch applies the universal language-anki skill and the Mandarin profile to the published package at commit 952db76256000b6720bdff1fb35c3a49ec509e93. The original Anki-Chinesisch.apkg and existing cards.tsv sources are untouched. Do not import the TSV files as replacements: their first fields are not IDs and some rows differ from the actual package.

- source-note-index.json: actual 1,235 original note IDs, card IDs, GUIDs, note types, decks and fields from the package.
- revision-plan.json: proposed exact old/new field changes, additional notes with collision-checked new IDs/GUIDs, all-note audit flags and source media mapping.
- build_package.py: creates a separate APKG copy with in-place note edits, only new IDs for additions, and automatic assertions that all old note/card IDs, GUIDs, old card records, review history, decks and media bytes survive unchanged.
- reviewed-notes.tsv (generated): ID-aware source for inspecting the revised package; not a legacy three-column import.
- build-report.json (generated): evidence for integrity and preservation checks.

The output package is a candidate for review, not a live collection migration. Audio files in the approved folder are documented as Alice; actual spoken content, voice and timing have not been independently listened to. Some earlier recordings require manual splits and some stroke glyphs require textbook verification. The learner's review history and exact mastered vocabulary are unavailable; flags are deliberately retained. Existing notes that already satisfy the review or require unresolved checks are kept rather than changed for its own sake. The legacy website and its TSV sources remain unchanged pending ID-aware reconciliation.

To build locally in this branch: python skill-review/build_package.py (Python 3.10+). The workflow also builds and checks the package on GitHub Actions. The user should back up their live collection and test the revised APKG in a separate profile. On a real import use update-existing-notes behavior, do not import/replace scheduling progress, and inspect counts; GUID matching depends on the existing collection and note type. No live Anki data has been changed.
