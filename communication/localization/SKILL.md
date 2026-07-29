---
name: localization
description: "Honor user-requested language/localization preferences in responses."
version: 0.1.0
metadata:
  hermes:
    tags: [language, localization, multilingual, session-preference, voice]
    category: communication
---

# Localization

## When to use this skill

Load this skill whenever the user asks to change the response language mid-session, such as:

- `pakai indonesia`
- `tolong pakai bahasa indonesia`
- `jawab dalam bahasa indonesia`
- `in Indonesian`
- `use Spanish`
- similar language-switching requests

This applies whether the user switches languages in the same message or as a follow-up instruction.

## What to do

When a language preference is requested, treat that language as authoritative from that point forward:

1. Honor the preferred language for the rest of the session unless the user explicitly returns to another language or requests mixed output.
- Match register and difficulty: casual if the user is casual, formal if the user is formal.
- Keep terminology accurate in the target language. If a standard term exists in that language, prefer it over anglicisms.
- For this user, default reply style is **short, direct, action-oriented Indonesian**; avoid over-explaining or apologies. If they say "ga usah bawel"/"sikat"/"lanjut", take the most direct next step without narration.
4. Avoid defaulting back to English for headings, code labels, or stylistic reasons when equivalent target-language form exists and is readable.

## Reference

See `references/language-switch-responses.md` for canonical request phrasing and examples.
