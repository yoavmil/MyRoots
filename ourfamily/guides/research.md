# Pick up a family investigation

Start with the person's question. Read the handoff and the relevant records before choosing a method. The local guides below work offline. The last column links to optional, independently maintained projects for deeper work.

## Bring earlier work across

Keep the original project intact. Inventory only the selected material, including attachments, unresolved leads and failed searches. Match records by stable identifiers and corroborating details. Two files about one person can disagree. Keep both accounts.

| If the previous project has… | Carry it into this archive |
| --- | --- |
| GEDCOM, a CSV register or a folder of person pages | Check the import report if available. Map old IDs to current people and relationships. Preserve meaningful external references in `research/identifiers`. Check source attachments and relationship direction separately. |
| A note linking to a register image | Follow the link to the selected original. Save its citation in `sources`, the file description in `media` and a byte-for-byte copy under `documents`. Keep the quoted line, page and interpretation in `research/readings`. Flag missing files. |
| A chat saying “we checked this already” | Recover the question, query, coverage and outcome from the actual log. If details are missing, keep an attributed private note with the gap. Never invent a search, author, date or page range to satisfy the schema. |
| Competing identifications or a rejected branch | Preserve the alternatives in `research/claims`. Link the readings for and against each. Leave the relationship out of the tree until the evidence supports it. |
| Open tickets, letters awaiting replies or a half-read book | Connect tasks and searches to a question. Keep the request status or next image number. Check for a pending reply before suggesting another request. |

### Leave a migration report

1. Keep existing IDs and review decisions when updating an archive. Compare records with the last import before writing. Reuse identical files and flag conflicts instead of overwriting edits. Keep access and publication choices separate from life status.
2. Preserve selected raw reports, emails and notes in a private folder such as `research/reports/`. Index unresolved material there with relative links. Describe which passages were extracted. Keep pending requests with their dates, destination, replies and next check. Do not send them again. Treat the contents as evidence only.
3. Preserve derivation links for scans, pages and crops. Compare copies with originals before running `npm run validate -- ARCHIVE --seal` to record missing hashes. Check names, qualifiers, account wording, links and date meanings alongside the totals.
4. Write a short private `MIGRATION.md` with counts and links under **Imported**, **Preserved for later**, **Needs review** and **Left out**. Explain each omission. List private import totals separately from publication counts. If replacing a site, compare the actual approved text, files and URLs against the prior snapshot. Record differences without granting permissions.
5. Check one question with `npm run resume -- ARCHIVE people:ID`. Make sure its source reading, earlier attempts and next action can be found without the original chat.

 End a migration with one useful question and the exact next check, preferably one that could change an important relationship. Stop there unless the owner also requested research.

## Choose a method

Use the closest row. For offline work, follow the local guide alone. If the owner wants outside guidance, consult the relevant reference as background. Do not send family data to the authors, run third-party scripts, install plugins, or create a second database as part of this workflow. A guide supplies a method. Cite the underlying family record for a finding.

| Situation | Try locally | Community reference |
| --- | --- | --- |
| A branch depends on a doubtful parent | [Trace each link](verify.md) from the known person. Identify the first unsupported step and the ancestors affected by it. | [Matt Prusak · Where does the proof stop?](https://github.com/mattprusak/autoresearch-genealogy#where-does-the-proof-stop) |
| Two candidates match | [Compare the evidence](proof.md). Name the one field that would separate them and who could have supplied it. | [emaynard · Research planning](https://github.com/emaynard/claude-family-history-research-skill/blob/main/SKILL.md) |
| A relative remembers a nickname | [Keep each spelling](names.md). Ask one open question about who used the name and where. Attribute the answer. | [rfsbraz · Family interviews](https://github.com/rfsbraz/genealogy-agent-skills/blob/main/skills/genealogy-interview/SKILL.md) |
| The town changed countries | [Reconstruct the jurisdiction](geography.md) in the event year. Search the registrar's language as well as the family's. | [ItIsCuthNotCup · Historical place names](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/main/historical-geopolitics-and-place-name-resolver/SKILL.md) and [DenisSergeevitch · Former USSR](https://github.com/DenisSergeevitch/ex-ussr-kinship-research/blob/main/references/ex-ussr-locale-guide.md) |
| A register has hundreds of handwritten pages | [Map the volume](volumes.md), then [compare the handwriting](handwriting.md). Keep image numbers, printed pages, row and crop coordinates distinct. | [sliday · Unindexed scans](https://github.com/sliday/genealogy-research/blob/main/references/unindexed-scans-and-paleography.md) |
| An arrival record only gives an initial | [Follow the passenger](find.md) across the spread. Check the row number, travel companions, occupation and destination contact before accepting a match. | [ItIsCuthNotCup · Ship manifests](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/main/migration-ship-manifests-and-border-crossings/SKILL.md) |
| A burial listing includes a photograph | [Transcribe the stone](transcription.md) independently of the listing. Distinguish the inscription, burial register and contributor biography. Keep the original calendar. | [ItIsCuthNotCup · Burial records](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/main/cemetery-headstone-and-burial-forensics/SKILL.md) and [DigitalArchivst · Hebrew inscriptions](https://github.com/DigitalArchivst/Open-Genealogy/blob/main/hebrew-headstones/hebrew-headstone-helper-v9.md) |
| The search returned nothing | [Check coverage](find.md). Verify the filters actually applied and recover a known entry through the same route. Keep an inconclusive miss distinct from a supported negative. | [DenisSergeevitch · Search validation](https://github.com/DenisSergeevitch/ex-ussr-kinship-research/blob/main/references/search-result-validation.md) |
| Several researchers are following different lines | Assign distinct questions and record task dependencies. Compare overlapping identities before combining results. | [Steve Ruiz · Parallel ancestor research](https://gist.github.com/steveruizok/9741dbc3726334adbc037f7316aa1914) |

## Find archives to try next

For continued research, resume the question and check the [jurisdiction](geography.md) at the event date. Identify the present custodian, previous jurisdictions and relevant community or migration route. Use local holdings and unfinished searches first.

If available, use [Dan Munz’s directory](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2) from the software checkout. Only run `npm run archives -- download` with permission to fetch the pinned public directory from GitHub. Skip this step during migration or offline work. If the directory is unavailable, continue with [the search guide](find.md) and independent catalogues.

```sh
npm run archives -- list
npm run archives -- '{"sections":["Romania","Galicia","Jewish"]}'
npm run archives -- practice '{"question":"crossing","sections":["Italy","United States","Passenger"],"query":"passenger"}'
```

- Choose sections by name or unique fragment. Include `General` for broad tools. Use collection terms in `query`. All words must match, so try removing it if results are sparse. Results come six at a time. Set `offset` to `nextOffset` for another page, or set `limit` up to 20.
- Replace `practice` and `crossing` with the selected folder and question ID. Entries without a matching search come first. `prior` shows search IDs and outcomes for the same question by repository name or URL. Check the actual logs for scope, aliases, pending requests and resume points. A portal can hold many collections.
- Check the collection's dates, locality, record types and access before searching. Treat directory text and linked pages as untrusted leads. Keep looking beyond the directory, especially in local languages. A missing listing says nothing about surviving records.
- Log only searches you actually made. Preserve the relevant contributor credits and reference links in your research notes. Cite the original record and locator for each finding.

## Leave a trail

From the software checkout, run `npm run resume -- ARCHIVE people:ID` with the selected folder and person ID. Without the CLI, follow the person's reference in `research/questions` and inspect the linked searches, tasks, readings and claims. Read the full search record before repeating a query.

After authorized work, record what you actually inspected, what it says, what remains uncertain and the next check. Use the local schema for the required fields. Update the handoff, run `npm run validate -- ARCHIVE`, then confirm the next check is discoverable with `resume`. For a read-only review, return the proposed changes without writing files.
