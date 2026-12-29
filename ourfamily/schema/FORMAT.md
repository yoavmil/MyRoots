# Archive format v2

The working archive is a folder. There is no required service, index, or hidden history database. Save UTF-8 JSON. Use Git or dated backups to keep revisions. Dates in a filename are never used to infer a family event. Missing folders are treated as empty collections.

## Quick reference

Start with family.json. Only version and title are required. The optional root is the person to focus on first. Settings affect the site.

```json
{
  "version": 2,
  "title": "The Marin family",
  "root": "rosa",
  "site": { "start": "Tree", "language": "auto", "accent": "pine", "contributions": true }
}
```

Use `site.language` to set the initial interface language. Choose `he` for Hebrew, `en` for English or `auto` to follow the title and fall back to the browser. Visitors can override the setting. Mark an individual portrait with `kind: "portrait"` and exactly one person ID in `people`. Group photographs use `kind: "photo"`.

Choose Tree, Timeline, Globe or Sources. Choose pine, clay or ocean. Set contributions to false for read-only access. Credentials belong in the server environment.

One object lives at people/rosa.json.

```json
{
  "id": "rosa",
  "name": "Rosa Marin",
  "life": "deceased",
  "aliases": ["R. Marin"],
  "status": "reported",
  "sources": ["letter"]
}
```

A companion sources/letter.json record could contain `{"id":"letter","title":"Postcard preserved by the family"}`. IDs are case-sensitive and scoped to a collection. Use short immutable slugs, never recycle them, and avoid case collisions. A generic address includes the collection, as in `people:rosa`. A field that identifies its target collection already uses just the ID.

Generated folders include schema/records.json with one JSON Schema per collection, and schema/study-example.json containing a fictional snapshot in its changes field. From the software checkout use `npm run schema -- people` to inspect just one definition. The snapshot and individual schemas check structure. The validate command also checks graph integrity, dependencies, evidence and date semantics.

## What views consume

| Collection | What to store once |
|---|---|
| people | Display name, variants and language/script, optional time and source for each name, life status, summary. Life can be living, deceased or unknown even when the date is missing. |
| relationships | Parent or guardian pointing toward child, or partner. Specify biological, adoptive, foster, step or unknown lineage only where supported. Use a reported sibling or collateral connection when the path is unknown. Derive grandparents and other paths by traversing confirmed links. |
| events | One event with participants, their roles, sources, per-person accounts, original date and place roles. A witness is distinct from a spouse. Multiple accounts can disagree. |
| places | One location with historical names, coordinates and precision. Only pair origin and destination on the same event. An archive's location says nothing about a person's residence. |
| sources | The bibliographic item or testimony. Distinguish repository, collection, reference, URL and access date. |
| media | Original or derived file associated with people, events and sources. The same image can be read multiple ways. Preserve original bytes separately. Optional `transcription` and `translation` are reader-facing text and follow the file’s visibility. Keep private working transcripts in readings. |
| notes | Authored contextual or personal accounts. Optional `kind` is `research`, `memory` or `anecdote`. Leave it out when unknown. Link one note to all relevant people and cite its own sources. Review any free text for personal details. |

Use documented, reported, possible or disputed to distinguish the standing of a family record. These are authored assessments. A valid record can still describe the wrong family. Keep unreviewed identities in claims and never auto-promote matching names.

Dates retain original text and optional calendar. Normalize only when a civil date is known. Use YYYY, YYYY-MM or YYYY-MM-DD. Use on/about/before/after/since/until for one date, between for uncertainty, period for duration, alternatives for competing possibilities and multiple for separate occurrences. Date filtering matches alternatives individually. It treats bounded intervals as candidates, and excludes open bounds. Legacy date/year/endYear fields remain supported. Use when alone on new events. Born and died are short display fields. Keep detailed evidence in events and claims.

### Publication and media

Every display record, including an organization, supports optional `published`. Only an explicit `true` selects the whole record. Omitted or false keeps it private. A legacy `private: true` still vetoes release. Relationships and files need their own approval. Life status is independent. The private person question and research log always stay out. Review embedded text, dates, aliases and scans separately.

A derived image can name its immediate parent. Pages are one-based scan positions. The optional region is [x, y, width, height] in pixels from the top left of the parent image or rendered page. Omit unknown values.

```json
{
  "id": "entry",
  "people": ["rosa"],
  "caption": "Register entry",
  "filename": "entry.jpg",
  "derivedFrom": { "media": "book", "page": 17, "region": [10, 50, 480, 96] }
}
```

Keep the file in `documents/entry/entry.jpg`. Use `npm run validate -- family --seal` after adding files to record missing SHA-256 hashes in media JSON. Plain validation is read-only. Changed bytes fail both checks. A new derivative gets its own ID and hash. Building an edition automatically hashes its copies. Hidden originals and their pointers stay out of the edition.

## What the next researcher needs

| Research collection | Purpose |
|---|---|
| questions | Subjects, question, priority, state, next step or closing decision. Include each person who should find it on resume. |
| searches | Individual attempt, timestamp, operator, repository, scope, literal query, spellings, filters, page ranges, method, outcome, result, optional cost and restart instructions. |
| readings | What the source says. Point to an exact locator, scan number, printed page, entry and optionally [x,y,width,height] in original pixels. Separate transcription, translation and observation. |
| claims | One proposition about one subject and optional object. Explain supporting and opposing readings. Unresolved contrary evidence requires dispute or rejection. A proposed explanation needs a test. |
| tasks | Follow-up work, assignee, deadlines, blockers, archive requests, related searches and completion result. Never infer permission to submit a request. |
| organizations | Employers, institutions, connections and their roles, places, events and sources. |
| identifiers | Originating system, foreign identifier, local subject and optional link. Namespace file pointers by import. |

Log a miss when an index produces no match. A negative requires documented coverage and a positive control showing the method worked. Blocked, quota-limited, partial and pending work needs instructions to resume. Record the exact pages examined. A successful fetch alone cannot establish a reading. Record concise findings and reasons, excluding credentials and private model deliberation.

Treat searches, readings, claims and external IDs as immutable by ID. Git review enforces this convention across revisions. Amend a reading or conclusion with a new ID and supersedes. Previous records remain addressable. Review claims that cite a superseded reading. The website writes only inbox proposals. A generated edition excludes earlier revisions and all study collections except approved organizations. The owner must still review the selected text and scans.

## File map and retrieval

Each family collection has its own folder at the root. Each research collection goes under research/ with the same name, for example research/questions/arrival.json. Keep original bytes in documents/<media-id>/<filename>. They are never inferred from a URL. Keep copies of large originals in a backed-up location.

From the software checkout these commands use the default family/ folder. For another archive, replace family with its path.

```sh
npm run find -- family "Rosa"
npm run find -- family '{"ref":"people:rosa"}'
npm run find -- family '{"from":"people:rosa","collection":"events"}'
npm run find -- family '{"year":1948}'
npm run resume -- family people:rosa
npm run resume -- family '{"question":"arrival"}'
```

Follow nextOffset with offset. A resume summary favors unfinished questions and the latest attempts. Use find from questions:ID for the full search history. The index lives in memory and is rebuilt from the files. You may also read and edit records directly. Keep Git diffs small. The validator checks one snapshot and cannot enforce append-only history across edits. A graph currently fits up to 10,000 records per collection, 6 MB of compact JSON and 12 MB before compaction. Media bytes are separate.

## Interoperability choices

- [FamilySearch GEDCOM](https://gedcom.io/specs/) and [GEDCOM 7](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) inform our import of individuals, family records, events and source pointers. We preserve a file's pointers in a namespace specific to that file. Reconcile a changed file manually before merging.
- [GEDCOM X](https://developers.familysearch.org/main/docs/gedcom-x) informs the distinction between the described source, the reading and the conclusion. We do not implement its wire protocol.
- [RootsMagic tasks](https://help.rootsmagic.com/RM12/working-with-tasks.html) inform the private log of unsuccessful attempts and upcoming work.
- [MyHeritage media transfers](https://www.myheritage.com/help/en/articles/12851303-do-my-photos-transfer-with-a-gedcom-file) and [GEDZIP](https://gedcom.io/gedzip/) illustrate why file links and possession of original bytes must be tracked separately.

Use npm run import with a GEDCOM file and a fresh target. The [read-gedcom parser](https://github.com/arbre-app/read-gedcom) reads the tree. Our adapter maps a subset of GEDCOM 5.5, 5.5.1 and 7.0 including names, relationships, common events, places and basic sources. It preserves the original file and lists unmapped tags by line. A changed export gets its own ID namespace. Reconcile before merging. Review life status, namesakes, unsupported tags, external media and parentage. No GEDZIP support, automatic external downloads or GEDCOM export yet.
