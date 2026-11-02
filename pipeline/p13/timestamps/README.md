# Pre-registration timestamps (independent of our own git dates)

`manifest_<commit>.json` holds the sha256 of every pre-registration record at the commit that precedes the corresponding
registered look or result; `manifest_all.json` combines them. A commit sha covers its whole tree, so the commit alone
binds every file; the per-file hashes are for reviewers who check a single document.

| commit | tag | what |
|---|---|---|
| ece3bff | `prereg/rp13-logged` | RP13 browser look logged (PREREG_R13, r11c, 6000 windows of 2023-12-01..07) before any window was played |
| 691ca83 | `prereg/rp13-amend-1` | Amendment RP13-1 (60 workers, coordinator does not play) registered with 0 rows played |
| 85eafbe | `audit/r14-brief` | audit brief AUDIT_PROMPT_R14.md committed before the audit ran |

External records (see `github_releases.json`, written by the coordinator when the releases were created):
GitHub releases on these tags; GitHub sets `created_at`/`published_at` server-side, independently of the git dates
we control. Routes that were NOT available from the coordinating machine (network policy or repository visibility):
Wayback Machine (repository private; web.archive.org blocked), OpenTimestamps calendars and RFC 3161 TSAs (blocked),
OSF (blocked). Zenodo is reachable; a deposit of `manifest_all.json` (DOI + server timestamp) needs the owner's token
or a manual upload at https://zenodo.org/uploads/new. The owner can also stamp `manifest_all.json` with OpenTimestamps
in a browser (https://opentimestamps.org, only the hash leaves the machine) and commit the `.ots` proof here.

Verify: `git show <commit>:<path> | sha256sum` must equal the manifest entry; `sha256sum manifest_all.json` must equal
the hash recorded in the external record (release body, Zenodo record, .ots).
