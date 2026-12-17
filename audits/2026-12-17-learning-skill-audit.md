# Deck audit — Language Flashcards Skill / How Learning Works

Date: 2026-12-17. Source: main, 44 cards.tsv files. Review of the visible source prompts/answers or word/Pinyin/meaning fields, selected example/audio fields, repository layout and index.html parser/reveal logic. Rules: [universal rules](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/LANGUAGE_LEARNING_RULES.md), [Mandarin profile](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/profiles/mandarin-original-skill.md), [learning science](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/main/research/HOW_LEARNING_WORKS.md). This is an audit and repair proposal, not an import. No deck rows, audio, note IDs, schedule or package changed.

## Inventory

| Group | Files | Source rows |
|---|---:|---:|
| Pinyin | 13 | 242 |
| Phonetic Foundations | 4 | 90 |
| Remaining Grammar / strokes | 19 | 175 |
| Vocabulary / reading / writing | 8 | 747 |
| Total | 44 | 1254 |

These are text rows, not independently verified Anki cards or notes. README advertises 1235 package cards. Current package Anki-Chinesisch.apkg and update38 have the same Git blob SHA 004a70285121755a007b84b6a7ee98b6f9cc09b4. The binary was not accessible for inspection. Note IDs, rendered Anki template, embedded audio and review history remain unverified. Known vocabulary for each lesson, the textbook itself, actual response timing, every recording's speaker/accuracy and silence duration remain unverified. No claim that unflagged cards pass all rules.

## P0 — incorrect feedback and broken retrieval

| Source (relative to Chinese Grammar/) | Line | Finding | Proposed front → back (English deck; verify existing example/audio before import) |
|---|---:|---|---|
| 11. Yes-No Questions with Ma/cards.tsv | 5 | "他忙吗？ — 不是。" does not answer the adjectival predicate naturally; no general yes/no equivalent for all predicates. | He asks 他忙吗 (tā máng ma)? Say that he is not busy. → 不忙 (bù máng). Replace incorrect example and audio, not just text. |
| 07. Negation Bu/cards.tsv | 11 | "不 negates everything else" is false; 没 also negates past/non-occurring events. | To say “I don't have any tea”, which word goes before 有 (yǒu)? → 没 (méi). Keep existing 没有 card and check redundancy; if duplicative, propose removal to user instead. Teach past-event negation separately only when covered. |
| 10. Measure Words/cards.tsv | 2 | Asks for a translation but gives an abstract pattern, mismatch. | How do you say “three books”? → 三本书 (sān běn shū). If an equivalent word-order card already exists, preserve that separately. |
| 08. Sentence Particle Le/cards.tsv | 3 | Sentence-final 了 is oversimplified as an action being done. | In 他不忙了 (tā bù máng le), what does 了 (le) tell you? → He is no longer busy. Example illustrates change, not completion in every context. |
| 20. L2 Grammar/cards.tsv | 7 | 一遍 alone = once through, not necessarily once more; 再 adds "again". | What does 一遍 (yí biàn) mean after a verb? → Once through. Use 再 only in explanatory feedback. |
| 20. L2 Grammar/cards.tsv | 2 | Ordinal pattern says number + noun, but its own example uses a measure word. | Where does 第 (dì) go? → Before the number. Keep 第一个 as feedback; do not imply classifier is optional everywhere. |
| 09. Ba Sentences/cards.tsv | 3 | Says verb always needs something after it and describes 打开 as something after 开; misleading. | In 请把书打开 (qǐng bǎ shū dǎkāi), which word says what to do to the book? → 打开 (dǎkāi). Explain the original pattern separately; check whether redundant. |
| 00. Pinyin/11. Distinguishing Tones and Sounds/cards.tsv | 94 | Pronunciation cue gives translation/Hanzi as graded answer, not sound production. | Say Bú yào lái aloud. → Reference audio (verified existing asset only). |
| 01. Phonetic Foundations/01. Syllables, Initials, Finals, Tones, Neutral Tone/cards.tsv | 41 | Nǎr → 哪儿 (where) is not pronunciation grading. | Say nǎr aloud. → Reference audio. If Hanzi/meaning retrieval is intended, explicitly ask for only one of those instead. |
| 01. Phonetic Foundations/03. Initials, -i, u-Finals/cards.tsv | 7 | yào → 要 (to want) also mixes purpose. | Say yào aloud. → Reference audio. |
| 19. Zai – To Be There/cards.tsv | 4–7 | Two listening prompts lack a visible audio reference in source; two speaking answers show Hanzi/English instead of audio as the criterion. | Listening: play verified audio on front → one intended Pinyin phrase. Speaking: say the shown Pinyin → play correct reference only after attempt. Check 10-second budget. |
| 04. The Adverb Hen/cards.tsv | 3, 5–7 | Very broad claims about 很 and bare adjectives, may mislead. | In a neutral reply about your health, complete 我___好 (wǒ ___ hǎo). → 很 (hěn). Distinguish neutral adjectival construction from emphatic 很 in a separate card if needed. Avoid absolute rules about contrast. |

Pinyin spelling source: the rule based on widest mouth opening is an unreliable way to place a written tone mark; prefer a/e, then o in ou, otherwise last vowel. See [Routledge Course in Modern Mandarin Chinese, Lesson 1, p. 12](https://s3-eu-west-1.amazonaws.com/s3-euw1-ap-pe-ws4-cws-documents.ri-prod/chinese-studies/9780415472517/Textbook_Lesson_1.pdf#page=12). Prefer concrete applications such as "Write hao with the third tone" → hǎo rather than lists of priorities.

### Website defects (static code inspection, not browser execution)
- index.html parseTSV lines 265–285 handles Question and Chinese headers, not Word. The reading and writing files have Word headers: 173 + 173 = 346 rows excluded by this parser. This does not establish that they are excluded from the APKG.
- index.html lines 525–552 and 579–590: ordinary 3-column Q&A cards have no front-example/audio rendering; example audio is only rendered on reveal. Therefore listening prompts of this type cannot actually be answered from the recording in the web quiz. Do not copy the same problem into Anki. Distinguish stimulus fields from feedback fields and hide transcript until reveal.
- index.html lines 554–556, 592–593: old vocab branch asks for Pinyin AND English meaning. If enabled for reading, choose exactly one graded response. Pinyin may be optional feedback on a meaning card, and vice versa.
- Verify web and Anki separately. The README counts and format descriptions are stale relative to current text sources. Do not update the APKG count to 1254 without opening it.

## P1 — excessive retrieval load and phonetics

- Distinguishing Tones and Sounds: source lines 2–7, 51,53,55,57,59,99 ask for three/four tone productions; lines 50,52,54,56,58,60,61,64,75,83,88,90,115 ask for three/four syllables heard. These 25 distinct rows alone violate the strict pair/atomicity design. Prefer separate one-syllable audio → Pinyin or one written tone → spoken reference. A sequence can be retained as a lesson exercise outside graded review. Avoid creating duplicate replacements if corresponding cards already exist.
- Phonetic Foundations/01: lines 2–10 mostly label syllable structure, line 11 enumerates tones, lines 19 and 46 list vowels, line 38 hears four tones. Lines 6 and 8 largely duplicate. Prefer usable pronunciation, spelling and listening, no required terminology. Neutral tone: ask how to pronounce the second syllable of 妈妈 (māma) → Short and light (verify audio). 
- Distinguishing Tones and Sounds: lines 26 (yuè/yè answer says final e rather than ie), 37–40 and 105/109 (retroflex vs non-retroflex with apical vowel differences), 80 (qiān/gàn: multiple dimensions), 102/106 (sì/xì, guǎn/juǎn: multiple dimensions). These are not uniformly controlled one-feature minimal pairs. Lines 106/109 explicitly name or implicitly change initial, but vowel articulation also changes. Move such items to a carefully scoped feature task, replace with true controlled pairs, or mark removal if duplicates exist. Examples such as jī/qī (same final and tone), mǎ/mā (same segments) are simpler controlled contrasts.
- Distinguishing Consonants lines 6,9,12,17–19: jiào/qiāo differs in tone and initial; shāo/juǎn in more than one dimension. Even if a question isolates one property, it is not a minimal pair. Use the existing jī/qī card rather than duplicate it; select a valid alternative pair only when supported by known vocabulary and verified audio.
- Tone pair feedback should be only contour numbers in prompt order (mǎ/mā → 214 · 55), without repeated syllables. Third-tone contour is citation-form convention; connected speech can differ. The profile's stricter answer-format rules remain in force. Initial/final pair feedback: only differentiating feature, not English example words or redundant syllable labels. Gray-box examples with both words and verified ordered audio.
- Some phonetic English analogies are approximate rather than exact (e.g. jiàn ≈ Jen; Mandarin r ≈ English measure; z ≈ kids). They must not be the sole pronunciation target. Give concise mouth cue and verified model; do not invent pronunciation or claim equivalence. The standard Mandarin description [Lee & Zee 2003](https://doi.org/10.1017/S0025100303001208) supports the phonetic distinction between initial positions and context-sensitive tone realizations.
- Grouped pronunciation prompts in Bilabial/Alveolar/Velar/Retroflex/Dental and Diphthongs/Glide Finals: a common movement may be a useful teaching cue, but grading several independent sounds is not. Keep individual production cards and avoid duplicate group facts.
- Negation Bu lines 6–7: three expressions heard/produced at once; split if these operations are missing, otherwise mark redundant. Pinyin → Hanzi is spelling, not pronunciation.

## P1 — grammar and writing

- Personal Pronouns lines 2–3,6–11: overlap for 们; multiple possessives; yes/no prompt; categorical "only people" oversimplifies usage. Use an actual plural or possession in one situation. 您们 is uncommon/nonstandard in many settings; retain only if textbook explicitly teaches it with usage note.
- Basic Strokes lines 2–33 teach descriptions; 34–65 are reverse description→stroke-name tests, many answers only Pinyin names. 32 rows in the reverse half risk testing labels instead of writing. Keep the actual writing goal: show a known character and ask to draw one named/visible stroke or draw the whole stroke from a cue, with diagram feedback. Do not delete all 32 automatically; a stroke name can be instructional scaffolding if useful to the course.
- Hen: see P0; distinguish usage from placement. 也 placement without companion function should be checked across deck.
- Demonstratives: lines 5–6 generic multiple alternatives; use a single scene (e.g. point at a nearby book → 这本书). Classifier and noun must be known. Near/far contrast valid if short.
- Copula: line 4 yes/no; replace with "Say 'I am busy' without 是 (shì)." → 我很忙 (wǒ hěn máng). Lines 5–6 overlap; avoid redundant abstract definitions.
- Measure Words: lines 4–6 broad category rules have exceptions; concrete learned nouns make grading unambiguous. Line 3 explanation redundant if position and usage already learned. 二/两 contrast should use concrete counting/classifier context.
- Ma: line 3 yes/no, line 7 yes/no; replace line 3 with "What changes in the original word order when you add 吗 (ma)?" → Nothing; check redundant with placement. Line 7 use one constrained example rather than a yes/no question. Line 5 correctness P0.
- Modal Verbs line 2 asks for 3 words; line 6 abstract category; several contrast cards overstate distinctions between 能/会/可以/可能 (会 may also indicate likelihood/future; 能 may be permission in context). Use one real choice such as "You learned how to swim. Which word fits 我___游泳 (wǒ ___ yóuyǒng), 会 or 可以?" → 会 (huì). Verify known words. Do not make 6 extra comparisons by default.
- Qing lines 2 and 7 ask object/subject terminology; better "In 请你坐 (qǐng nǐ zuò), who sits?" → 你 (nǐ), only if 坐 known. Avoid two redundant role cards. Use one concrete request with 请 and one function card.
- Question Words lines 3–4 conflate examples; target one choice or function. No full classification.
- Coming and Going line 2 generic and very long example; target one direction or order in a short familiar scene, e.g. "A friend comes downstairs toward you. Complete 下___ (xià___)." → 来 (lái). Existing line 3 already tests contrast; avoid duplicate. Two feedback sentences on separate lines, no middle dot between sentences.
- Verbs with Fixed Nouns lines 2–3 overbroad claim and two events at once. Ask "Class is over. What does the teacher say?" → 下课了 (xiàkè le). Separate 上课了 only if missing. For line 4 distinguish sentence-final 了 from other uses; do not overgeneralize to all separable verb-object structures.
- Zai: see P0. Keep one location/availability meaning per target, use Pinyin parenthetical for grammar prompts.
- L2: 第/一遍 corrections above; keep verb/noun distinctions of 要 as separate contexts, check missing companion cards. No new terms needed.

## P1/P2 — vocabulary, reading and writing

- Basic Chinese→English has 80 rows; reverse has 75. Five forward items do not have an exact reverse counterpart in that Basic folder: 早上好, 晚上好, 不好意思, 不好, 多少钱. 不好意思 appears in Lesson 2 reverse; check all concepts across folders, not counts alone. Other folders may have relevant variants or audio.
- Chinese→English Basic lines 67,72 have identical 说 shuō prompts with different meanings; lines 69,71 identical 看 kàn prompts with different meanings. English prompts "how much" also map to 多少 and 多少钱 in forward data; distinguish quantity vs price. Do not treat natural synonyms as incorrect. Add a short disambiguating cue to both directions where needed, e.g. 看 kàn (书) → read; 看 kàn (黑板) → look at. The cue must not disclose a tested answer. Verify examples are on the correct side.
- Lesson 2 Chinese→English lines 79,88 both 不好意思 with distinct glosses; keep one meaning per cue, e.g. bump into someone vs politely get attention; existing Basic card overlaps. Check duplicate concept across lessons without changing positions.
- Lesson 1 伯伯 means father's older brother or respectful address in context, not any uncle. Reverse "uncle" is ambiguous given Chinese kinship terms. Use "father's older brother" for the family sense. 爸爸 vs 爸, 他/她/它 and plural tāmen: written prompts can distinguish characters, spoken prompts cannot distinguish same-sound forms without contextual information. Choose specific modality.
- Lesson 1 您们: usage caution as above. 吗: avoid merely "question particle" as graded terminology; ask what it does in a simple sentence, or ask which word turns a statement into a yes/no question.
- Basic/Reading and Lesson 2: 英国 Yīngguó = UK/Britain, not specifically England. 觉 jué gloss "to think" is not a good free-standing beginner production target; clarify actual textbook word/context (often 觉得 juéde for "think/feel") before editing; do not silently substitute a new word or alter textbook order. 银行 “bank” disambiguate financial institution on reverse. 卷 juǎn “roll” clarify verb/noun sense. 上/下/过/起 and other directional words require context; 说/看/学/学习 have multiple legitimate mappings.
- 很: isolated gloss “very” is not valid for every neutral adjectival use; give a clear sense-specific cue. 不是 does not mean a universal negative “no”; use “is not” or response to a 是 question.
- Reading Word/Pinyin/Meaning rows: choose Hanzi→meaning OR Hanzi→Pinyin. Other field can be feedback and is not separately graded. For example 零, answer either "zero" or "líng" according to the target, not both. Writing: Pinyin/meaning→write target Hanzi, with clear context for homophones; treat a familiar lexical unit as one output where practical, otherwise split or move lengthy motor practice outside ordinary review with permission. The actual Anki card template was not inspected.
- Strict profile expects Chinese→English, English→Chinese, audio→Pinyin and Pinyin→spoken reference where appropriate; a text prompt with audio attached is not equivalent to a listening recall card. Source vocabulary folders have bilingual directions and separate reading/writing but no dedicated listening/speaking folders in this tree; determine actual coverage from Anki templates before adding companions. Do not bulk-create four copies of every word. 
- Selected example inspection: Lesson 1 lines 7–8 use number + 个 with omitted noun; natural only if referent known; provide short clear context where appropriate. Basic reading uses audio references such as u2_ling.mp3 in sentence field; file name alone does not establish that the audio reads the whole sentence. Check every example against actual known-vocabulary list, correct tone sandhi and meaning, and compare audio to intended text. Strict Alice/Jessica, one voice/card, combined word+sentence pause 0.6s. README mentions earlier Alessia clips, so voice provenance must be verified; do not assume current cards all use these voices.

## File-by-file source review index (all 44)

Rows below are inventory, not pass counts. "Review" means examined source prompt/answer fields, with noted categories; media/known-vocab/ID checks still pending for all. Paths relative to their top-level folder.

| Group / folder | Rows | Main repair or review focus |
|---|---:|---|
| Grammar / 00. Pinyin / 00. Pinyin Basics | 10 | Replace abstract spelling definitions with spelling applications; oversimplified characters/sound distinction |
| Grammar / 00. Pinyin / 01. Bilabial and Labiodental | 9 | Group duplication; verify spoken model and listening stimulus |
| Grammar / 00. Pinyin / 02. Alveolar | 9 | Group duplication; model and listening placement |
| Grammar / 00. Pinyin / 03. Velar | 7 | Group duplication; h mouth cue and audio |
| Grammar / 00. Pinyin / 04. Retroflex | 9 | Group duplication; English approximation, audio |
| Grammar / 00. Pinyin / 05. Palatal | 6 | Approximation and audio, separate perception/production |
| Grammar / 00. Pinyin / 06. Dental | 7 | Group and z/c approximations, audio |
| Grammar / 00. Pinyin / 07. Simple Finals | 11 | o/e English analogies and rounding; listening audio |
| Grammar / 00. Pinyin / 08. Diphthongs | 9 | Generic group vs individual, English approximations |
| Grammar / 00. Pinyin / 09. Nasal Finals | 8 | Ending distinctions, ong sound, audio |
| Grammar / 00. Pinyin / 10. Glide Finals | 14 | Duplicate groups; listening vs actual pronunciation |
| Grammar / 00. Pinyin / 11. Distinguishing Tones and Sounds | 125 | Multi-tone rows, non-minimal pairs, wrong response modality |
| Grammar / 00. Pinyin / 12. Distinguishing Consonants | 18 | Non-minimal pairs, listening audio and contrast format |
| Grammar / 01. Phonetic Foundations / 01. Syllables, Initials, Finals, Tones, Neutral Tone | 46 | Terminology, lists, spelling, neutral tone and response modality |
| Grammar / 01. Phonetic Foundations / 02. Initials, Diphthongs, Nasals, 3rd-Tone Sandhi | 7 | Duplicate comparisons, context-specific tone sandhi and yes/no |
| Grammar / 01. Phonetic Foundations / 03. Initials, -i, u-Finals | 6 | Contextual sound, y spelling vs articulation, modality |
| Grammar / 01. Phonetic Foundations / 04. yī-Sandhi, Spelling, Characters | 31 | Taxonomy and duplicate apostrophe; concrete stroke-order applications |
| Grammar / 02. Personal Pronouns | 10 | Redundancy, compound recall, register and context |
| Grammar / 03. Basic Strokes | 64 | Draw strokes rather than name classification |
| Grammar / 04. The Adverb Hen | 7 | Accuracy, function vs placement, redundant theory |
| Grammar / 05. Demonstratives Zhe Na | 7 | Concrete scene and measure-word use |
| Grammar / 06. Copula Shi | 5 | Replace yes/no, reduce overlap |
| Grammar / 07. Negation Bu | 11 | Wrong general rule, triple audio/production |
| Grammar / 08. Sentence Particle Le | 5 | Sentence-final change/new situation, not general completion |
| Grammar / 09. Ba Sentences | 3 | Incorrect overgeneralization, practical pattern |
| Grammar / 10. Measure Words | 9 | Prompt-answer mismatch, actual nouns |
| Grammar / 11. Yes-No Questions with Ma | 6 | Wrong predicate response, yes/no prompts |
| Grammar / 12. Requests with Lai | 2 | Keep two useful functions/patterns, verify examples |
| Grammar / 13. Modal Verbs | 14 | Multiword recall, ambiguous comparisons and natural usage |
| Grammar / 14. Requests with Qing | 6 | Object/subject jargon, actual action |
| Grammar / 15. Questions with Question Words | 3 | One question word or choice per cue |
| Grammar / 16. Doing Something Briefly | 2 | Useful pattern/function; verify pronunciation/context |
| Grammar / 17. Coming and Going | 2 | Overlong response/example, focused contrast |
| Grammar / 18. Verbs with Fixed Nouns | 3 | Two independent meanings and overly broad claim |
| Grammar / 19. Zai – To Be There | 8 | Missing front audio, wrong speaking target, placement |
| Grammar / 20. L2 Grammar | 8 | 第 and 一遍 corrections; companion coverage |
| Vocabulary / 01. Lesson 1 - Hello / 01. Chinese to English | 36 | Kinship precision, 您们, grammatical senses |
| Vocabulary / 01. Lesson 1 - Hello / 02. English to Chinese | 36 | Kinship and spoken/written homophones, ambiguous cues |
| Vocabulary / 02. Basic / 01. Chinese to English | 80 | Identical prompts with different expected answers |
| Vocabulary / 02. Basic / 02. English to Chinese | 75 | Five local companion gaps, sense ambiguity |
| Vocabulary / 02. Basic / 03. Reading (Characters only) | 173 | One graded reading relation, Word schema unsupported by website |
| Vocabulary / 02. Basic / 04. Writing (Draw the character) | 173 | Actual drawing, disambiguation, Word schema unsupported by website |
| Vocabulary / 03. Lesson 2 - Thanks / 01. Chinese to English | 87 | 不好意思 duplication, gloss accuracy, contextual senses |
| Vocabulary / 03. Lesson 2 - Thanks / 02. English to Chinese | 87 | Disambiguated production, gloss accuracy, audio |

## Safe repair order

1. Correct objectively wrong language feedback, including associated examples/audio. Repair web stimulus placement and Word parser separately; check real rendering.
2. Map one operation to each old note ID using a full current Anki export. A row path/line is not a note ID. Keep old IDs for equivalent corrections, and one equivalent successor where a multi-target card is split. Changed retrieval direction may need a distinct note; do not silently transfer scheduling history to a different skill.
3. Replace terminology, redundant comparisons and lists with actual language practice. Identify existing equivalent cards first; propose deletions separately for user approval, never delete/move/reset on import.
4. Check textbook prerequisites and audio; use established vocabulary. Mark every unknown verification explicitly. Verify examples and accepted answers, play recordings, measure pause and actual card timing. 
5. Check full collection/card counts, note/card IDs, deck IDs, due positions and rendered front/back against baseline before producing a new package. Preserve order and existing deck structure. No mass additions merely to fulfill a phase label; acquisition, automation and transfer are flexible design distinctions.
6. Only with actual review history: flag recurring errors early and mandatory review after 20 attempts at 0% success; cannot identify such cards from source TSV. Don't infer a schedule problem without review logs.

Status: source-level audit complete across 44 files; import-ready repairs NOT certified. No changes to original cards made.
