# 11.1: the assistant's draft, checked (1 Dec 2026)

**The draft:** `reply-1.txt`, a fresh general-purpose Claude agent's reply to `message-1.txt`, unedited.
**Checked against:**
- the primary sources in `research-1.md`;
- our screens in `assets/screens/` (YouTube's help page, Runway's terms, the USCO report pp. iii, 18, 27);
- the film's records.

## Kept (right, and checked)
| Claim | Checked against |
|---|---|
| Tick YouTube's AI disclosure: yes, because the film "generates a realistic scene that didn't actually occur" | YouTube help page 14328491 (screen yt-genai-must.png) |
| The upscale and the grade alone don't trigger it ("minor edits") | Same page, exempt list: "Color adjustment or lighting filters"; "Video sharpening, upscaling or repair" (yt-genai-exempt.png) |
| Disclosing doesn't limit reach or earnings; consistent non-disclosure risks a label, removal or YPP suspension; YouTube may auto-label | Same page (text read 1 Dec 2026) |
| Runway §4.4: no ownership claim; no restriction on commercial use; a training licence | runway.com/terms-of-use, last updated 23 Oct 2026 (runway-terms-4-4.png) |
| Runway §10.1(a): "OUTPUTS MAY NOT BE UNIQUE AND SIMILAR OUTPUTS MAY BE GENERATED FOR OTHER USERS" | Same page; our own read on 1 Dec 2026 |
| Prompts alone don't make you the author; selection and arrangement can be protected | USCO Part 2 p. 18 and p. 27 (the report itself; the assistant read summaries) |
| S3, the pirate ship, is the assistant's unedited draft prompt (task 03231bc0) | m01-01 takes.json ("made_by": "A fresh Claude Sonnet assistant ..."); m04-01 RECORDS |
| The reaction shot's task ID was missing from the files we gave it | True: it's lesson 1.2's take. **Filled in:** shot-2-take-2-many-actions, task b055641d, SHA-256 7db5ed371339… (m01-02 takes.json) |
| Ama is invented; the voice is a stock voice | bible.md; m04-04 RECORDS (stock voice "Maya") |

## Changed
1. **"a fully AI-generated short film".**
   - **Why it's wrong:** the takes are generated, but the choice of takes, the cut, the timing, the sound layering and the grade notes are human (Modules 1, 4, 10).
   - **Why it matters:** that human part is the film's copyright claim (USCO p. 27), and the line writes it away in our own description.
   - **Fix:** "AI-generated picture and sound, cut, mixed and graded by …".
2. **"ElevenLabs audio models" for the sea and the bell.**
   - **Why it's wrong:** our records name Runway's Sound Effects model, not its maker. Only the music (Eleven Music v2.5) and the shout (Eleven v4, stock voice "Maya") are recorded as ElevenLabs.
   - **Fix:** say only what the record says.
3. **"All five shots".**
   - **Why it's wrong:** the film has six shots from five takes; the flag take is used twice (S4, S6).
4. **The music as a second disclosure trigger.**
   - **Why it's wrong:** YouTube's case is music "that's the main focus of the video". Our score sits under the picture, so it isn't.
   - **Fix:** the realistic scene is the trigger. The music is still named in the description.
5. **"specifically to 'generates a realistic scene ...'"**
   - **Why it's wrong:** the help page describes one Yes or No under "AI use" in the Attributes section, with no sub-choice.
   - **Fix:** select Yes.
6. **Anthropic's Consumer Terms for the drafted prompt.**
   - **The problem:** which Anthropic terms apply depends on how you use Claude (consumer or commercial), and we didn't check that.
   - **Fix:** dropped from the log. The point that matters stays: an AI-drafted prompt adds no human authorship.
7. **The EU.** The assistant said it didn't check this; it was honest about its scope.
   - **The rule:** EU AI Act Art. 50 has applied since 2 Aug 2026. For an evidently fictional work, disclosure in "an appropriate manner that does not hamper the display or enjoyment of the work" is enough.
   - **Fix:** the end-credit line is how we meet it. Whether the Act applies to an individual posting a short film is a question for a lawyer.

## Open (the assistant's, kept as checks)
- **Runway's help article on Eleven v3:**
  - Our research read it: "Eleven v3 is a third-party audio generation model from ElevenLabs, available on Runway".
  - Runway's terms have no carve-out for third-party models, so the music, sea, bell and shout are Runway outputs under §4.4.
  - Our record names "Eleven v4" for the shout, while Runway's help documents v3. We cite our record.
- **Runway's commercial-use clause** is "subject to your compliance with the Agreement".
