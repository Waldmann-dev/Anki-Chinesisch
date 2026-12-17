# Practical re-audit of the Mandarin deck — 17 December 2026

## Scope and method

This report supersedes the **repair recommendations** in [the earlier full source audit](2026-12-17-learning-skill-audit.md), where those recommendations would remove useful grammar patterns or practical contrasts. It supplements rather than discards the factual findings. The updated [Language Flashcards skill](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/9d0709aae8b5a805a0fa7392a6fd582b562033da/.agents/skills/language-anki/SKILL.md) and its [rules](https://github.com/Waldmann-dev/ANKI-language-MCP/blob/9d0709aae8b5a805a0fa7392a6fd582b562033da/LANGUAGE_LEARNING_RULES.md) govern this pass.

Deck snapshot: `0906fc54b5761ac97cd549fd8033dba1a7aa4676`. GitHub comparison against the earlier audit commit `1a75cad5026d8fad7ea21edd08f001e9458861c0` shows only README changes. All 44 TSV sources and 1,254 previously inventoried rows remain unchanged. The earlier complete source-field review was reused and reassessed against the simpler rules; 19 grammar/phonetics files were directly reread for this pass. This is not a second independent row-by-row read of all 1,254 rows. The deployed Render MCP was not called; the pinned repository skill/rules are the basis. No live Anki template, note ID, review history, audio waveform, voice or prerequisites were newly verified. All changes below are proposals, not import instructions.

## Decision rule: retain, refine, repair, split, or investigate

- Retain a correct, short, useful grammatical pattern. A pattern with multiple components is one assessable relationship, not several unrelated facts.
- Refine the prompt if it asks for a translation but the answer is a pattern. Do not change the pattern into a translation merely to shorten it.
- Keep the main answer separate from the gray feedback example. A full explanatory example is not an extra graded task.
- Repair wrong feedback, ambiguous prompts and wrong stimulus placement first. Split only genuinely independent targets, and check existing equivalents before adding anything.
- Keep useful two-item comparisons. Do not split a single distinction just because two forms appear. No terminology quizzes, long lists or full conjugation tables.
- Recall before reveal, feedback after the attempt, spaced reviews by the scheduler. No new learning phases, target retention setting, or mandatory extra application cards.
- Use known vocabulary only, and the course's exact audio/format rules. Unknown prerequisites and media remain blockers.

## 1. Retain the useful core — grammar

These are examples of the correct **types of cards to preserve**, not a blanket pass on their audio or examples. Line numbers include the header.

| File under Chinese Grammar | Line | Main answer worth retaining |
|---|---:|---|
| 10. Measure Words | 2 | Number + measure word + noun. Change the question, not the answer. |
| 11. Yes-No Questions with Ma | 2, 4 | At the end of the statement; turns a statement into a yes/no question. These are distinct core targets. |
| 06. Copula Shi | 2, 3 | Subject + 是 + noun; subject + 不是 + noun. |
| 07. Negation Bu | 2, 3, 4, 8, 9, 10 | Position, tone change, meaning, 有 position/existential sense and its negation. Shorten wording where necessary, not the core rule. |
| 04. The Adverb Hen | 2, 6, 8 | 很 position and basic use, 也 position. Refine qualifiers where needed. |
| 05. Demonstratives Zhe Na | 5, 6, 7 | Demonstrative + classifier + noun, required slot, near/far contrast. Review overlap rather than deleting. |
| 08. Sentence Particle Le | 2, 5, 6 | 太 + word + 了 pattern, emphatic use, sentence-final placement. |
| 09. Ba Sentences | 2, 4 | Pattern and purpose; refine the incomplete pattern, keep the construction as a rule. |
| 12. Requests with Lai | 2–3 | Use and ordering pattern, retained from unchanged earlier audit. |
| 13. Modal Verbs | 3–5 | Negation, permission question, modal-before-action pattern. |
| 14. Requests with Qing | 3–5 | Polite request, invitation, pattern. |
| 15. Questions with Question Words | 2 | Question word stays in the place of the missing information. |
| 16. Doing Something Briefly | 2–3 | Repetition pattern and brief/softened action, retained from unchanged earlier audit. |
| 17. Coming and Going | 3 | 来 versus 去 as a direction contrast; simplify prompt and keep the contrast. |
| 19. Zai – To Be There | 2–3, 8–9 | Availability pattern/use, asking where, meaning of 哪儿. Refine wording. |
| 20. L2 Grammar | 2–9 | Ordinal, 几, 一遍, 要 position/use cards; correct specific inaccuracies below. |

## 2. Concrete repair proposals — grammar

The third column is the **graded main answer**. The last column belongs in the gray box; it is not an additional question. Example text is a draft. Reuse an existing recording only after checking that it matches exactly; never attach an old recording to changed text blindly. Existing audio tags are present for many examples, but file content and voices were not checked. If two sentences form the example, use separate lines.

| File / line | Proposed English front | Proposed back | Gray example |
|---|---|---|---|
| 10. Measure Words / 2 | When you count books, where does the measure word go? | Number + measure word + noun. | 三本书 (sān běn shū) — three books. Existing audio reference: l1_san_ben_shu.mp3. |
| 10. Measure Words / 8 | When do you use 两 (liǎng) to mean two? | Usually before a measure word. | 两本书 (liǎng běn shū) — two books. Existing audio reference: l1_liang_ben_shu.mp3. |
| 10. Measure Words / 9 | When counting or counting things, what is the usual difference between 二 (èr) and 两 (liǎng)? | 二: counting numbers. 两: before measure words. | 二 (èr) — two · 两本书 (liǎng běn shū) — two books. Prefer one verified paired recording; existing audio includes 十二 too, so check before reuse. |
| 11. Yes-No Questions with Ma / 3 | What happens to the statement's word order when you add 吗 (ma)? | It stays the same. | 他忙。 (tā máng) — He is busy. / 他忙吗？ (tā máng ma) — Is he busy? Put on separate lines. Existing paired recording reference. |
| 11. Yes-No Questions with Ma / 5 | Someone asks 他忙吗 (tā máng ma). What part do you repeat to answer? | The adjective, positive or negative. | 他忙吗？ (tā máng ma) — Is he busy? / 不忙。 (bù máng) — Not busy. Replace incorrect 不是 recording; audio blocked until verified. |
| 11. Yes-No Questions with Ma / 6 | How do you build a question using 可以 (kěyǐ) and its negative? | 可以 (kěyǐ) + 不 (bù) + 可以 (kěyǐ). | 我可以不可以进来？ (wǒ kěyǐ bù kěyǐ jìnlái) — May I come in? |
| 11. Yes-No Questions with Ma / 7 | How do you end a 可以不可以 (kěyǐ bù kěyǐ) question? | Without 吗 (ma). | Same existing question as line 6. |
| 07. Negation Bu / 2 | Where does 不 (bù) go when you say you do not do something? | Before the action or describing word. | 我不好。 (wǒ bù hǎo) — I am not fine. |
| 07. Negation Bu / 11 | How do 没 (méi) and 不 (bù) differ when negating 有 (yǒu) and a present state? | 没 negates 有; 不 negates a state. | 我没有茶。 (wǒ méiyǒu chá) — I have no tea. / 我不忙。 (wǒ bù máng) — I am not busy. Keep separate lines and existing paired audio if correct. |
| 04. The Adverb Hen / 2 | Where does 很 (hěn) go in a simple statement about how someone feels? | Subject + 很 (hěn) + adjective. | 我很好。 (wǒ hěn hǎo) — I am fine. Keep one example. |
| 04. The Adverb Hen / 3 | What does 很 (hěn) often mean in an ordinary reply such as 我们很好 (wǒmen hěn hǎo)? | It need not mean “very”. | 我们很好。 (wǒmen hěn hǎo) — We are fine. |
| 04. The Adverb Hen / 5 | What can a bare adjective imply in a simple statement without 很 (hěn)? | A contrast or comparison. | Existing 我很好 example shows the neutral alternative only; a contrast example and matching audio need verification. Do not assert this happens in every context. |
| 04. The Adverb Hen / 7 | How do you describe someone as good or busy without 是 (shì)? | Use an adjective directly, often with 很 (hěn). | 我很忙。 (wǒ hěn máng) — I am busy. Existing companion audio reference from Copula Shi. Review overlap with line 6. |
| 06. Copula Shi / 4 | How do you describe someone as busy instead of using 是 (shì)? | Subject + 很 (hěn) + adjective. | 我很忙。 (wǒ hěn máng) — I am busy. Review overlap with 很 cards. |
| 06. Copula Shi / 5 | When do you use 是 (shì) to describe who someone is? | To identify or classify someone. | 我是学生。 (wǒ shì xuésheng) — I am a student. |
| 08. Sentence Particle Le / 2 | How do you build a strong exclamation with 太 (tài)? | 太 (tài) + adjective + 了 (le). | 太好了！ (tài hǎo le) — Great! |
| 08. Sentence Particle Le / 3 | What does sentence-final 了 (le) often signal? | A new or changed situation. | 他来了。 (tā lái le) — He has arrived. |
| 08. Sentence Particle Le / 4 | What does sentence-final 了 (le) tell you about the time by itself? | It does not specify a tense. | 他来了。 (tā lái le) — He has arrived. |
| 09. Ba Sentences / 2 | How do you arrange a sentence with 把 (bǎ) when acting on a specific thing? | Subject + 把 (bǎ) + thing + action with detail. | 请把书打开。 (qǐng bǎ shū dǎkāi) — Please open the book. |
| 09. Ba Sentences / 3 | What kind of action normally follows 把 (bǎ) and the thing? | An action with a result or other detail. | 请把书打开。 (qǐng bǎ shū dǎkāi) — Please open the book. Do not teach that 打开 is added after 开. |
| 02. Personal Pronouns / 3 | What do you add to a pronoun to make it plural? | Add 们 (men). | 他们是老师。 (tāmen shì lǎoshī) — They are teachers. Remove six-row pronoun table from this card, not from lesson material. Review overlap with lines 2 and 10. |
| 02. Personal Pronouns / 6 | Where does 的 (de) go when you say something belongs to someone? | Pronoun + 的 (de) + noun. | 我的书 (wǒ de shū) — my book. |
| 02. Personal Pronouns / 7 | How can you refer to a group of teachers using 老师 (lǎoshī)? | Add 们 (men). | 老师们来了。 (lǎoshīmen lái le) — The teachers have arrived. |
| 02. Personal Pronouns / 11 | With ordinary nouns, what kind of group can 们 (men) mark? | A group of people. | 老师们来了。 (lǎoshīmen lái le) — The teachers have arrived. Avoid an absolute ban inconsistent with 它们; personification also exists. Review redundancy. |
| 05. Demonstratives Zhe Na / 5 | How do you build “this book” using 这 (zhè)? | 这 (zhè) + measure word + noun. | 这本书 (zhè běn shū) — this book. Keep pattern; do not make a translation-only card. |
| 13. Modal Verbs / 2 | Which word expresses “would like to” before an action? | 想 (xiǎng). | 她想喝茶。 (tā xiǎng hē chá) — She would like to drink tea. Check existing 要 and 得 targets before splitting. |
| 13. Modal Verbs / 4 | How do you build a question asking for permission? | 可以 (kěyǐ) + verb + 吗 (ma). | 可以进来吗？ (kěyǐ jìnlái ma) — May I come in? A subject is optional in context. |
| 13. Modal Verbs / 5 | Where does a word such as 可以 (kěyǐ) go before an action? | Subject + modal + main verb. | 我们可以进来。 (wǒmen kěyǐ jìnlái) — We may come in. “Modal” may be replaced by “can/want/must word” if unclear to learner. |
| 14. Requests with Qing / 2 | In a request with 请 (qǐng), who is being asked? | The person after 请 (qǐng). | 请你们读一读。 (qǐng nǐmen dú yi dú) — Please read it briefly. |
| 14. Requests with Qing / 7 | In a request with 请 (qǐng), who performs the requested action? | The person after 请 (qǐng). | Same example as line 2. Potentially redundant; do not delete automatically. |
| 15. Questions with Question Words / 2 | Where does 谁 (shéi) go when you ask who someone is? | In the place of the missing information. | 他是谁？ (tā shì shéi) — Who is he? |
| 17. Coming and Going / 2 | When you combine a direction such as 进 (jìn) with 来 (lái), which comes first? | Direction + 来 (lái) / 去 (qù). | 他进来了。 (tā jìnlái le) — He came in. Restrict to this compound pattern; not every verb requires two complements. |
| 17. Coming and Going / 3 | How do 来 (lái) and 去 (qù) show the direction of movement? | 来: toward here. 去: away from here. | 她下来了。 (tā xiàlái le) — She came down toward me. / 他下去了。 (tā xiàqu le) — He went down away from me. Keep one contrast. |
| 18. Verbs with Fixed Nouns / 2 | Which word completes 上 (shàng) when referring to attending or starting class? | 课 (kè). | 上课 (shàngkè) — attend/start class. Existing audio may include 下课; check. |
| 18. Verbs with Fixed Nouns / 3 | The teacher says 下课了 (xiàkè le). What is happening? | Class is over. | 下课了！ (xiàkè le) — Class is over! Check whether 上课了 needs a separate card or already exists. |
| 18. Verbs with Fixed Nouns / 4 | Where does sentence-final 了 (le) go in 上课 (shàngkè)? | After the whole expression. | 上课了！ (shàngkè le) — Class is starting! Do not generalize to all uses of 了. |
| 19. Zai – To Be There / 2 | Where does 在 (zài) go when you say someone is there? | Subject + 在 (zài). | 你爸爸在吗？ (nǐ bàba zài ma) — Is your dad there? |
| 19. Zai – To Be There / 8 | What is the pattern for asking where someone is? | Subject + 在哪儿 (zài nǎr)? | 陈老师在哪儿？ (chén lǎoshī zài nǎr) — Where is Teacher Chen? |
| 20. L2 Grammar / 2 | Where does 第 (dì) go to make an ordinal number? | Before the number. | 第一个 (dì yī gè) — the first one. No misleading noun pattern. |
| 20. L2 Grammar / 7 | What does 一遍 (yí biàn) mean after an action? | Once through. | 再读一遍。 (zài dú yí biàn) — Read it once more. 再 supplies “again”; prefer a verified example without 再 if possible. |

These are row-level draft repairs, not 42 confirmed errors or a deletion list. Some are wording improvements; others are factual corrections. Existing pattern/usage coverage must be checked before applying replacements.

Other focused checks: Measure Words lines 3 and 10 overlap other useful cards; line 4/6 examples lack a full noun. Demonstratives lines 2–3 should distinguish nearby/far; line 6 should avoid universally banning the bare demonstrative+noun construction. Modal Verbs lines 7–10,14–15 should scope comparisons to learned skill, ability, permission or possibility rather than imply universal mutually exclusive meanings. Personal Pronouns line 5 should ask **write** if distinguishing 它 from 他/她; all sound tā. Review whether 您们 is an actual course target. Retain the course-specific form only with appropriate usage context.

## 3. Pinyin, tones and sound discrimination

Reuse the unchanged earlier audit for all 13 Pinyin and 4 phonetic foundation files. Fresh checks of Distinguishing Tones and Sounds (125 rows), Distinguishing Consonants (18), and Phonetic Foundations/01 (46) confirm:

- **Retain valid practical comparisons**: tone pairs such as mǎ/mā and aspiration pairs such as bó/pó, jī/qī and kàn/gàn. The question can present two items because the graded target is one difference. Under the strict Mandarin profile, a tone contrast answer is just `214 · 55` for mǎ/mā (source line 8), without repeating Pinyin. Use the existing example pair and matching audio only if verified. Citation-form contours are not a promise of connected-speech realization.
- 25 distinct rows in Distinguishing Tones and Sounds have three or four tone/syllable productions or identifications: production lines 2–7,51,53,55,57,59,99; listening lines 50,52,54,56,58,60,61,64,75,83,88,90,115. These are reasonable **lesson exercises**, but excessive as one independently graded review. Select separate single-tone targets where not already covered. Do not turn every list into new cards without checking existing equivalents.
- Line 17 lì/lǜ has the same fourth tone and a different final; retain the valid contrast. Keep it. Line 26 yuè/yè should contrast üe with ie, not e. Line 80 qiān/gàn is not a controlled minimal pair, but could be a general listening exercise; distinguish those purposes. Lines 102,106,109 include different articulatory dimensions. Lines 37–40 and 105 involve position differences with context-dependent apical vowel realizations; keep only when the intended feature can be reliably isolated, not categorically reject useful pronunciation practice.
- Distinguishing Consonants lines 6,12,18 jiào/qiāo differ in initial and tone; lines 9,17,19 shāo/juǎn differ in several aspects. They can support a lesson, not a strict minimal-pair card. Lines 2–5 and other genuine one-feature contrasts should remain. Line 112 cī/sī is not just puff vs English s; distinguish release vs continuous hiss accurately, then use an approved concise feature answer and audio.
- Phonetic Foundations/01 lines 12–17,20–29 and 47: **retain practical Pinyin spelling questions**, including tone mark placement and final r. They train an actual useful skill. Remove the misleading “widest mouth opening” explanation from line 18 and individual answers; the spelling convention is a/e, then o in ou, otherwise last vowel. If the task is a pattern, preserve that pattern or split the conditions when they are independently assessed. Lines 2–10 mostly test labels/definitions and duplicate material; lines 19,46 are lists; lines 42–45 describe categories. Review whether these are genuinely necessary to use Pinyin; prefer actual production cues. Do not remove practical stroke order or spelling merely because it has a rule.
- Keep familiar English approximations as a teaching aid when accurate, but not as the only model. Correct examples such as jiàn compared with English “Jen” with a mouth cue and verified Mandarin audio; no IPA needed.
- Speaking cards such as Distinguishing Tones and Sounds line 94 and Phonetic Foundations/01 line 41 must ask the learner to speak and provide the recording after the attempt, not grade Hanzi translation. Listening cards must play the stimulus first. Check actual Anki templates separately from web quiz behavior.

## 4. Vocabulary, reading, writing and examples

The 8 vocabulary source files (747 rows) are unchanged; retain the earlier audit's practical findings. Apply targeted repairs rather than mass redesign:

| Finding | Practical action |
|---|---|
| Duplicate prompts 看 (kàn) and 说 (shuō) with different expected meanings | Specify a short known context; accept legitimate synonyms when the cue does not distinguish them. Keep one meaning per cue. |
| 多少 / 多少钱 | Distinguish quantity from price in the cue, not by arbitrary grading. |
| 伯伯 → uncle | Use “father's older brother” for this family sense. |
| 不好意思 has overlapping glosses across folders | Keep distinct situations if they test useful senses, otherwise flag redundant copies for approval. |
| 英国 gloss England | Correct to UK/Britain, not specifically England. |
| Basic folder has five fewer reverse rows (80 vs 75) | Check missing companions across the entire deck and actual note templates, not raw row counts alone. 不好意思 already occurs in Lesson 2. |
| 他/她/它 and plural homophones | Reading/writing can test script; spoken responses cannot distinguish identical pronunciation without specifying script or context. |
| Reading and writing files, 173 rows each | Keep both if they train distinct goals. For reading, grade either meaning or Pinyin; the other may be feedback. Writing requires actual production of Hanzi. The old web parser ignores Word headers. |
| Stroke cards (64 rows) | Keep useful drawing cues, stroke shapes and actual order. Reverse description→name cards should be checked for practical purpose; do not discard an entire writing deck or replace it with vocabulary. |
| Multiple examples or large feedback tables | Keep one concrete example (two only for a true contrast); known words, English meaning, appropriate audio. Preserve useful lesson tables outside the card. |

## 5. Priority and next steps

1. **Correct factual errors first:** 吗 answer example, 没/不 overgeneralization, 一遍 gloss, 第 pattern, 把 explanation, inaccurate glosses. Correct corresponding audio rather than reusing an unrelated recording.
2. **Preserve patterns and repair cues:** measure words, demonstratives, modal verbs, 请, 了, directional forms. Keep good short rules. Check actual duplicate targets; no automatic deletion.
3. **Repair hearing and speaking**: verify front audio and reference-after-recall behavior. Check the actual card template. The web quiz parser/render issues from the prior audit remain separate from Anki and unmodified.
4. **Reduce genuinely overloaded tone sequences and terminology prompts**, not every short comparison or grammar rule.
5. **Clarify vocabulary and companion coverage**; use only known words and verified assets. No bulk addition to reach an arbitrary number of cards.
6. Before any import, obtain actual note IDs, schema and review history. Preserve note IDs for equivalent repairs, reuse one when splitting if feasible. No deletes, moves, reordering or schedule changes. The 20-attempt/0% rule cannot be assessed from TSV.

Status: practical reassessment and targeted source verification complete; import-ready repairs not certified. No original card, media file, web quiz, Anki package or schedule changed.
