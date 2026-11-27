# Resume after cloning or pulling a learning repo

Use this when returning to a learning repository in a new chat, on another computer, or after pulling its latest changes. Continuity depends on the agreed learning records being available in this checkout.

## Recover the learning state

If the repo has an agreed learning home or current-goal file, begin with it and its Learning Brief. Read only the top ~30–40 lines (newest entries) of the active topic journal. Skip the central `LEARNING-JOURNAL.md` index, detailed plan, topic README, and question bank unless the active topic is unclear, route details are missing, or you are running a quiz. Do not load unrelated journals or repeat history already summarized in the brief.

Ask the agent:

> Use the teacher skill to resume my learning in this repository. Start with the agreed learning home / Learning Brief and read only the latest entries of my active topic journal. Skip the central index, full plan, and topic README unless needed for the next step. Summarize my current goal, milestone, relevant evidence, open questions, and next step in 2–4 lines, and ask whether I want to continue before teaching.

If shortcuts are unavailable:

> Read skills/teacher/SKILL.md and follow it. Start from [path to my learning home or Learning Brief] and read only the latest entries of the active topic journal. Skip the central index, plan, README, and unrelated topics unless needed for the next step.

If the current topic is unclear, clarify it before opening topic journals. Do not paste a whole journal into a prompt if the agent can read the agreed files locally. If it cannot access files, provide only relevant excerpts you are comfortable sharing.

## Confirm or correct the checkpoint

Check that the agent read the latest records, not an old copy. Correct anything that changed:

> The plan is still current, but [change]. Update your understanding and suggest how the next step should change before we continue.

If the home file, index, or a required topic record is missing:

> Tell me which files you could read and what is missing. Do not infer my progress. I can provide the correct records or help set up a continuity index.

## Continue and save the next checkpoint

Once the summary is accurate, say:

> That checkpoint is accurate. I have [time] today. Continue from [next step], using [preferred study style if relevant].

At the end, update the agreed record (reviewing the diff in your editor saves chat tokens):

> Add a concise newest-first entry to the agreed current topic journal (and update the central index only if cross-topic info changed). Record my proposed approach, guidance needed, whether I report acceptance, and 1 revisit point. Keep my report separate from demonstrated evidence. Update the file directly and give me a ≤5-line summary to review in the diff.

Only include files in Git according to the agreed tracking policy. Keep private notes out of shared history unless you deliberately chose to track them and confirm that choice.

If no saved learning state exists, you can provide what you remember or begin a one-off lesson. Journals are optional; see the [progress journal guide](05-progress-journal.md) to agree on a structure.
