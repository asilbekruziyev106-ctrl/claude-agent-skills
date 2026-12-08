# YouTube upload limits and conventions

Hard limits (YouTube rejects or ignores the field):
- Title: max 100 characters. No `<` or `>`.
- Description: max 5,000 characters. No `<` or `>`.
- Tags: max 500 characters in total. YouTube counts the commas between tags, and a tag with a space is counted with quotes around it (+2).
- Chapters: first timestamp must be `0:00`; at least 3 timestamps; each chapter at least 10 seconds; timestamps in ascending order, written in the description as `M:SS Label` or `H:MM:SS Label`.
- Hashtags: more than 60 in the description makes YouTube ignore all of them. Only the first 3 show above the title.

Soft conventions (not enforced, but affect clicks):
- Search results usually show ~60–70 characters of a title. Put the hook in the first 50.
- Only ~150 characters of the description show before "more". Line 1 must sell the click and contain the main keyword.
- Thumbnail text: 2–5 words, readable at phone size, not a repeat of the title.
- Shorts: vertical 9:16, up to 3 minutes. The first 1–2 seconds decide if people keep watching.

Translated metadata:
- YouTube Studio → Video → Languages → "Add language" lets the creator add a translated title and description per language. Viewers whose YouTube language matches see the translated version.
- Chapter timestamps must be copied unchanged into every translated description, or chapters break for those viewers.
