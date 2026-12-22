# Mandarin recall edition · Update 44

[Download the 810-card package](Anki-Chinesisch.apkg) · [Review all 1,235 decisions](audits/recall44-results.tsv) · [Verification](audits/recall44-report.json)

274 revised, 536 unchanged. 425 character reading, handwriting, stroke and component tasks omitted from this edition. The full [original update 43](Anki-Chinesisch-update43.apkg) remains available. Pinyin spelling practice stays. No personal learning history was used. Media references and archive bytes were checked. Recordings were not auditioned individually.

For existing users, back up before updating. Importing the deck does not remove previously installed cards. [Card-ID search for omitted tasks](audits/recall44-excluded.txt) lets you review matches and suspend them locally. Check the selection before changing anything. Use the package for updates, as the quiz TSV files do not carry Anki identity.

## Previous versions and historical documentation

# Anki - Chinese

> **Handbook: [How Learning Works](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/HOW_LEARNING_WORKS.md)** — the science of understanding, active recall, spaced repetition, automaticity and transfer, with practical learning and flashcard examples.

Anki deck for learning Chinese, in English (for English learners).

## Live Quiz (Website)

Try the cards in the browser, no Anki needed:

**https://waldmann-dev.github.io/Anki-Chinesisch/**

The quiz loads all `cards.tsv` live from this repo. Cards with audio show a 🔊 button (audio loads from the repo).

## Anki Package (.apkg) – One File, Everything Included

> **Update 43 – Reading:** Lesson 1 now has a Reading (Characters only) subdeck containing 12 cards from Basic; Basic Reading retains 161. No new note or card IDs. All 173 reading cards show only Chinese characters and one Chinese example before reveal; Pinyin, audio (play button only), English meaning, and the example translation appear afterward. [Reading-only update](Anki-Chinesisch-reading-update43.apkg) and [test report with exact move search](audits/2026-12-17-reading-update43-report.json). Existing cards may not move automatically on APKG import; use the verified card-ID search and Change Deck in Anki instead. Do not delete/recreate cards.

> **Update 42 – existing vocabulary only:** [Small update package (382 existing notes)](Anki-Chinesisch-vocabulary-update42.apkg). No new note/card IDs, no scheduling changes; the audio is an unlabelled play button on the Chinese side. Chinese and English example sentences stay on their respective sides. The Anki 25.9.2 core importer was tested on a disposable update-39 collection, with no additional cards and retained progress; see [test report](audits/2026-12-17-vocabulary-update42-report.json). Back up before import. If your local note types or IDs differ or AnkiMobile skips the update, do not delete/recreate cards; use the desktop update options or export the actual deck for diagnosis.

> **Update 40 – bilingual vocabulary layout (17 Dec 2026):** All 382 existing translation cards (191 matched pairs) were checked and refreshed. Chinese side = characters, Pinyin, one Chinese example with Pinyin, labeled Chinese audio. English side = meaning and the same example in English. On each card the opposite-language answer is hidden until reveal. The two existing note types are refreshed in place; no IDs, deck positions, schedules or media changed. Reading-only, handwriting, grammar and phonetics content is unchanged. See [verified layout audit](audits/2026-12-17-vocabulary-layout-report.json). Back up your collection; import the APKG in recent Anki with note updates enabled and note-type updates enabled (choose Always for note types if the old layout remains; this can overwrite customized templates). Leave learning progress import off. Do not bulk-import TSVs as new notes.

> **17 Dec 2026 source revision:** 123 existing card rows were refined in 32 source files without adding, removing or reordering rows. The [ID-preserving package updater](scripts/patch_practical_cards.py) uses the original published APKG and records exact matches and skipped rows; the verified package updates 107 existing notes; 16 source revisions could not be matched safely and were skipped. All existing note/card IDs, GUIDs, card scheduling and media were retained. Do not bulk-import TSVs as new notes.

Download **[Anki-Chinesisch.apkg](Anki-Chinesisch-update43.apkg)** (1235 cards, audio + images included), double-click / import in Anki – cards + audio + images come in together, no separate file copying needed.

(Alternative: import the individual `cards.tsv` + copy MP3s flat into `collection.media`, see Audio below.)

## Structure

Structure mirrors Anki: each subdeck is a numbered folder, like in the Anki deck overview.

- `Chinese Vocabulary` (top-level)
  - `01. Lesson 1 - Hello` – 54 cards in two directions (no own cards, only subdecks)
    - `01. Chinese to English` (27) – Front: Character + Pinyin, Back: English
    - `02. English to Chinese` (27) – Front: English, Back: Character + Pinyin (same audio)
- `Chinese Grammar`
  - `00. Pinyin` – no own cards, only subdecks (71 cards total)
    - `00. Pinyin Basics` (20), `01. Bilabial and Labiodental` (6), `02. Alveolar` (5), `03. Velar` (4), `04. Retroflex` (5), `05. Palatal` (5), `06. Dental` (4), `07. Simple Finals` (7), `08. Diphthongs` (6), `09. Nasal Finals` (5), `10. Glide Finals` (4)
  - `01. Phonetic Foundations` – no own cards, only subdecks (98 cards total)
    - `01. Syllables, Initials, Finals, Tones, Neutral Tone` (53), `02. Initials, Diphthongs, Nasals, 3rd-Tone Sandhi` (14), `03. Initials, -i, u-Finals` (4), `04. yī-Sandhi, Spelling, Characters` (27)

Total: 223 cards (169 Grammar + 54 Vocabulary). Flat rule: a subdeck is the deepest level, no sub-subdecks, cards directly in the subdeck – EXCEPTION: Vocabulary has two direction subdecks (Chinese → English, English → Chinese).

Pronunciation cards ask *how* to pronounce a group of sounds (e.g. "How do you pronounce the bilabials?", "How do you pronounce the fricatives?"), not *which* sounds belong to a group – place-classification cards ("Which initials are bilabial?" etc.) were removed on purpose. "How do you pronounce X?" cards use the letter's own audio (e.g. `[sound:initial_p.mp3]` = pō), not a whole-word example.

## Card formats

- `Chinese Grammar` (Pinyin + Phonetic Foundations): Q&A knowledge recall (no exercises).
  Columns: `Question | Answer | Example`
- `Chinese Vocabulary`: vocabulary, two directions.
  Columns: `Question | Answer | Example` (`01. Chinese to English`: Question = Character + Pinyin, Answer = English; `02. English to Chinese`: Question = English, Answer = Character + Pinyin)

Example column: Chinese character + Pinyin + English in parentheses, e.g. `你好 nǐ hǎo (hello)`. One example per card if sensible, else `–`.

Import in Anki: File > Import, choose the .tsv, set separator to Tab, map fields.

## Audio

- `audio/Elevenlabs/Lektion1/` – 127 card audios (ElevenLabs, Voice Alice, model eleven_v4): single words (e.g. `ni_hao.mp3`), 21 initial names (`initial_b.mp3` = bō, …), 25 finals in first tone (`final_a.mp3` = ā, …). Linked in cards via `[sound:…]` in the Example column.
- `audio/Lektion1/` – 17 BLCUP lesson tracks (full dialogues / phonetics exercises / classroom phrases), named `NN_dialogue_….mp3`. Lesson audio, NOT linked in cards.
- `audio/Alessia/` – 13 voice clips from Alessia's Instagram Reel "20 MUST-KNOW Chinese Words" (DYy4tcMtFa6), her own voice for the 13 new Basic words (e.g. `05-zao-shang-hao.mp3`). Linked in cards via `[sound:…]` in the Example column; the website falls back to this folder when a file is not in `audio/Elevenlabs/Lektion1/`.

In Anki: copy all MP3s **flat** into `collection.media` (subfolders don't matter for `[sound:]`, only filenames).

## Tongue diagrams (images)

- `images/` – 10 mouth cross-section diagrams in textbook style (red tongue, green contact point, labels with Pinyin + IPA): `tongue_bilabial.png`, `tongue_labiodental.png`, `tongue_dental.png`, `tongue_alveolar.png`, `tongue_retroflex.png`, `tongue_palatal.png`, `tongue_velar.png`, `tongue_nasal.png`, `tongue_lateral.png`, `tongue_fricative.png`.
- Linked in cards via `<img src="tongue_XXX.png">` in the Example column (pronunciation-group cards, individual "How do you pronounce X?" cards, fricative/lateral/nasal definition cards, nasal-final cards, and the 3 difference cards b/p, d/t, g/k).
- In Anki: copy the 10 PNGs **flat** into `collection.media` too (same as the MP3s – `<img>` needs only the filename). On the website they load from `images/` automatically.

## How to add a lesson

1. Create folder `<Parent>/NN. Title/` (NN = 00, 01, 02, ...)
2. Add `cards.tsv` in the same format
3. Keep numbering lesson-wise, always `NN. Title`

## Card authoring rules and Agent Skill

The language-independent authoring skill, research and MCP server have moved to **[ANKI-language-MCP](https://github.com/Waldmann-dev/ANKI-language-MCP)**. For this deck, use the [universal rules](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/LANGUAGE_LEARNING_RULES.md) together with the [original Mandarin course profile](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/profiles/mandarin-original-skill.md) and [full original rulebook](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/research/MANDARIN_ORIGINAL_RULEBOOK.md). Existing card data, audio, note IDs and deck structure are unchanged.
