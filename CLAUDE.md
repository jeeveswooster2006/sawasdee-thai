# Nong Chang & Family

Families learn Thai, French, Spanish, Italian and English together at nongchang.co.uk. Write for parents in plain British English. The aim is to help a family try a free five-minute lesson together.

## Current scope

- Focus on helping families find and try the app. Keep the feature freeze. Fixes, tidying and requests prompted by user feedback remain in scope when agreed.
- This public repository holds course content. The app, family references, private artwork and working notes belong in the separate private workspace.
- Keep personal details, internal schedules, service identifiers and work logs out of this repository. Never request passwords or keys.
- For owner work, read the current `RULES.md` on the private app repository’s `claude-notes` branch. Read only the notes relevant to the job. From the paired private app checkout, `git fetch origin claude-notes` followed by `git show FETCH_HEAD:RULES.md` reads the guide without switching branches. Use the same ref for other notes. If you cannot access them, report the gap and continue work that needs no private context or permission.

## To-do list (keep this up to date: the twice-weekly reminder reads it)

The current list is in `HANDOVER.md` on the same private `claude-notes` branch. For the twice-weekly reminder, read its **To-do list** section and report outstanding items only. If the file is unavailable, report that the list could not be checked. Never infer that the list is empty. Update tasks in that private file only.

## Course changes

- Look up each language in `courses.json`. Match words by meaning and recording, since IDs vary between languages. English uses the pinned `base` on the `english` branch. Sentence audio uses `sentences`.
- Keep public source artwork and large media on `originals`. Keep the main content snapshot below 50 MB. Never store private family media on any branch here.
- Check changed text, pronunciation, IDs and matching audio. Preserve Thai tone marks. Preview changes before release.
- A commit does not authorise a release. Moving `live.json` requires explicit permission to publish. Follow the private release checks and verify the live files afterwards.

## Social content

- Give all five languages equal weight in general posts. In a language-specific group, lead with its language and mention the others.
- Use approved references. Check anatomy, props and the finished result at phone size. Animals hold nothing. Mark AI-made material accurately.
- Use the private posting rules for the channel. An old booking or example never grants permission.
