# TIMESTAMPS: independent timestamps for the RP13 pre-registration commits

Prepared 2026-11-02 (UTC) on the worktree branch `claude/r14-audit` by the R14 audit workflow, from the git objects of
`lFalcoNl/fc-abr-ml` (`main`). **Nothing in this file was published**: no tag was pushed, no release, deposit,
registration or archive request was made, and no external service was written to. The owner performs every publishing
step (section 4); the coordinating sessions were asked not to (section 6). The real-browser test RP13 is running and
has no result; wherever its result will go this file says `<RP13: pending>`. Every service pointer in section 8 is
marked unverified: the help pages of GitHub, OSF, Zenodo, the Internet Archive, IETF, OpenTimestamps and Software
Heritage were outside this session's allowed network domains and could not be opened.

## 1. Why a timestamp outside git

- A commit id is the sha1 of its tree, parents, author line, committer line and message: it binds the exact content of
  every file, but the dates inside it are written by the committing machine's clock and can be set to anything.
- The three commits carry SSH signatures (`gpgsig` header in each commit object) and GitHub reports them
  `verified: true, reason: valid` (section 2). A signature proves which key signed, not when: its date is the same
  self-asserted committer date.
- A record held by a third party that contains the commit id, or the sha256 of a manifest that lists the commit id and
  the per-file hashes, with that third party's own clock, proves the content existed **no later than** the record's
  time. It cannot prove the content did not exist earlier, and it does not need to: a pre-registration must be shown to
  precede the first contact with the sealed data and the first result.
- Order that a reviewer can check: external time of the protocol record < first RP13 rows pushed < the single final
  analysis (`gate_r13.py final`). RP13 workers are pushing sealed shards now, and the final analysis has not run. An
  external record obtained **before the final analysis** keeps that order checkable from the record alone; a record
  obtained later still proves that the files were not altered after its time, but the order then rests on GitHub's own
  records (section 2) and on the commit history.

## 2. Evidence already in hand (read-only; nothing was written to GitHub)

| commit | what it registers | committer date (self-asserted) | GitHub `verified_at` (GitHub's clock) | push event (GitHub's clock) |
|---|---|---|---|---|
| `ece3bff4192866f128829451155bc955104b911f` | RP13 browser look logged in `TEST_LOOKS.jsonl` before any window was played (PREREG_R13, r11c, 6000 windows of 2023-12-01..07, 10 machines); test13 PASS in LEDGER | 2026-10-31T18:37:25Z | 2026-10-31T18:37:27Z | 2026-10-31T18:37:29Z (`github_push_events.json` on `main`) |
| `85eafbeffc13e2b0512a191649caf4e2c961b80f` | audit brief `AUDIT_PROMPT_R14.md`, committed before the R14 audit ran | 2026-11-02T18:13:26Z | 2026-11-02T18:13:41Z | not matched by the coordinator's head-only search |
| `691ca83f436bd35ab10c82ffe6a48db532106243` | Amendment RP13-1 (60 workers, coordinator does not play) registered with 0 RP13 rows played or pushed; `R13.lock` rewritten | 2026-11-02T18:44:18Z | 2026-11-02T18:44:22Z | not matched by the coordinator's head-only search |

Read on 2026-11-02 from this session with `gh api repos/lFalcoNl/fc-abr-ml/commits/<sha> --jq '.commit.verification'`
and `gh api repos/lFalcoNl/fc-abr-ml`; stored in `pipeline/p13/timestamps/github_commit_verification.json`. The
repository is **private** (`visibility: private`; an anonymous fetch of its page and of the mirror
`ghostCODERWEB/fc-abr` returns HTTP 404); it has **no tags and no releases** on GitHub. The coordinating checkout holds
three local, unsigned, unpushed annotated tags created 2026-11-02T19:14:22Z (`prereg/rp13-logged` -> ece3bff,
`prereg/rp13-amend-1` -> 691ca83, `audit/r14-brief` -> 85eafbe); they exist nowhere else.

What this evidence is and is not. `verified_at` and the push event are GitHub server times at which a commit with this
exact id already existed: for ece3bff, 2 and 4 seconds after its committer date. They are the strongest independent
evidence that exists today. They are also records of the same provider that hosts the repository, visible only to
accounts with read access while the repository is private, and (for events) kept for a limited time (the coordinator's
note says 90 days; GitHub's documentation could not be opened from this session). Section 4 adds records that another
party holds and that a reviewer can read without access to the repository.

## 3. The manifests: what they cover

Written by `pipeline/prereg_manifest.py` (purely local: read-only `git rev-parse`, `cat-file`, `show`, `log`; one JSON
file per commit; no network, no repository writes). Each manifest records the commit id, tree id, parents, author and
committer with dates, subject, whether the commit object carries a signature, the suggested tag name, and for each
requested path at that commit its git blob id, size and sha256; paths that do not exist at the commit are listed under
`absent_at_commit`. The `verify` key holds the shell recipe of section 5.

```
python3 pipeline/prereg_manifest.py write <commit> [--repo DIR] [--out DIR] [--what TEXT] [--tag NAME] [--note PATH=TEXT] <path> ...
python3 pipeline/prereg_manifest.py verify pipeline/p13/timestamps/<commit>.json [--repo DIR]
python3 pipeline/prereg_manifest.py recipe pipeline/p13/timestamps/<commit>.json
```

The manifest files and their sha256 as written on 2026-11-02 (the value the owner carries into each external record;
recompute with `sha256sum` on the committed file before publishing and use the recomputed value if the coordinator
regenerated the file, since `generated_utc` changes while the hashes inside do not):

| manifest | sha256 of the manifest file | paths hashed at the commit (sha256) |
|---|---|---|
| `pipeline/p13/timestamps/ece3bff.json` | `ae4f7dc4ec021b16b127f5303de5a2f41cf4f07b263d4ec55fc9cd43d2ec7d7c` | `pipeline/PREREG_R13.md` `f3267c4019ef9bf310451b583bca83d2fa55ae8febefb426c8e98acc2ae14714`; `pipeline/R13.lock` `26778c77991c49ca3774ea904e310cd8daa9d9f1aef8e0230bef644cc6c7b509`; `pipeline/TEST_LOOKS.jsonl` `74e44407e373b03a9d8191cb7556df307f17a93b346ddd5fc17bbb166fb0a7d2`; `pipeline/R13_DESIGN.md` `39dbc520349687ba86e0db577d45eb8c672a7873535ed4a8a2112207073fac2f`; `pipeline/p13_runs/draw_r13.json` `2edd5bbb7ecdbe23cded3b1548a53434ca05cfc3bbc56ce8d785cfd994479222` |
| `pipeline/p13/timestamps/691ca83.json` | `2e93d692ab39c924c6f6433570fbe21b57462a4335618cd0b36c2424fa3721e8` | `pipeline/AMENDMENT_RP13_1.md` `122a01167a2668ce9ea2429198e6ee79df3a21d3641f88718d60633224692c05`; `pipeline/gate_r13.py` `9c31e309653b8b8ab1ea1cdc181efcab7afb8486a94a2fe173fdeaa4c1991a3b`; `pipeline/R13.lock` `f5bef5dce30a81c79ad3860742ee44be4c5c1709e3a3a6e0a2cbc74e8c0c7e5f`; `pipeline/LEDGER.jsonl` `0f17d54cdc5d3ec0f00e54fd691dd2b96087f7ba82e5f0dd2c6e68c5f374114f` |
| `pipeline/p13/timestamps/85eafbe.json` | `3d15769903b2b5f278454fac0440f7ea25496c63b610f3e1127eb8adcf6749ab` | `pipeline/AUDIT_PROMPT_R14.md` `f53812825800ec7a9e9d173c3953b27a7f42aa0369d6100860de87488502e712` |

Notes.
- `pipeline/p13/draw_r13.json` does not exist at ece3bff and is recorded as absent: the draw record is
  `pipeline/p13_runs/draw_r13.json` (601 bytes, file metadata only: seed 20261113, the shuffled never-read months,
  confirm13 2023-11-01, test13 2023-02-01, rp13 2023-12-01). Its sha256 `2edd5bbb...` is the `draw_sha256` of the rp13
  look in `TEST_LOOKS.jsonl`; `AMENDMENT_RP13_1.md` section 2 cites the same hash under the name `p13/draw_r13.json`,
  a path slip in that text, not a different file.
- The rp13 look line (last line of `TEST_LOOKS.jsonl` at ece3bff) binds the candidate (`cand_r11c.json`
  `12e335a7...`), the lock (`R13.lock` `26778c77...`), the week and the draw hash; the manifest of ece3bff therefore
  covers the candidate and the draw indirectly through those hashes, and the lock covers every locked code file.
- The commit id itself binds the entire tree (every file, including those not listed); the per-file hashes exist so
  that a reviewer can check one document without cloning the repository.
- These hashes agree with the coordinator's manifests on `main` (`pipeline/p13/timestamps/manifest_<commit>.json`,
  commit 2cdf4f7) for every shared path; the two sets differ only in file names and schema. Both can be published.

## 4. How the owner obtains independent timestamps

Common first step, on the owner's machine, after the coordinator has committed this directory to `main`:

```
git clone https://github.com/lFalcoNl/fc-abr-ml.git && cd fc-abr-ml        # or: git fetch origin && git checkout main
for c in ece3bff 691ca83 85eafbe; do python3 pipeline/prereg_manifest.py verify pipeline/p13/timestamps/$c.json; done
sha256sum pipeline/p13/timestamps/*.json                                      # the values to carry into every record
```

Do this before `gate_r13.py final` scores if at all possible (section 1). The options are independent; two of them
from different providers (for example A plus B or C) are what a reviewer usually asks for.

### A. Signed, dated GitHub release on an annotated tag

Evidence produced: a tag signed with the owner's key (GitHub shows "Verified" when the key is registered to the
account), the release's `created_at` and `published_at` set by GitHub's server, and the manifest files stored as
release assets with GitHub's upload time. Trade-offs: the fastest route and the one reviewers of code expect; the
record is held by the same provider as the repository, so it is not a second party; while the repository is private
the release is visible only to collaborators (the dates do not change if the repository is later made public); a tag
can be moved and a release deleted by anyone with write access unless tag protection or immutable releases are
enabled (GitHub documents such options; not opened from this session). Steps:

1. Configure signing once (`git config user.signingkey ...`; `gpg.format gpg` or `ssh`) and add the same key to the
   GitHub account under signing keys, so the tag shows as verified.
2. Create the tags on the exact commit ids (the names are the ones proposed in `pipeline/p13/timestamps/README.md` on
   `main`; the coordinator's local unsigned tags of the same names were never pushed and must stay unpushed):
   ```
   git tag -s prereg/rp13-logged  ece3bff4192866f128829451155bc955104b911f -m "RP13 look logged before any window; manifest ece3bff.json sha256 <value from sha256sum>"
   git tag -s prereg/rp13-amend-1 691ca83f436bd35ab10c82ffe6a48db532106243 -m "Amendment RP13-1, 0 rows played; manifest 691ca83.json sha256 <value>"
   git tag -s audit/r14-brief     85eafbeffc13e2b0512a191649caf4e2c961b80f -m "Audit brief before the audit; manifest 85eafbe.json sha256 <value>"
   git tag -v prereg/rp13-logged prereg/rp13-amend-1 audit/r14-brief
   git push origin prereg/rp13-logged prereg/rp13-amend-1 audit/r14-brief
   ```
   (Copy the ids from the table in section 2 or from the manifests; never retype them.)
3. Create one release per tag. Web: repository -> Releases -> "Draft a new release" -> choose the tag -> title, for
   example "Pre-registration RP13: look logged (ece3bff)" -> paste the manifest's JSON into the description together
   with the line `sha256(<manifest file>) = <value>` -> attach the manifest file as an asset -> mark it a pre-release
   -> publish. CLI equivalent:
   ```
   gh release create prereg/rp13-logged pipeline/p13/timestamps/ece3bff.json --verify-tag --prerelease \
      --title "Pre-registration RP13: look logged (ece3bff)" --notes-file pipeline/p13/timestamps/ece3bff.json
   ```
4. Record what GitHub returned and hand it to the coordinator to commit:
   `gh release view prereg/rp13-logged --json tagName,createdAt,publishedAt,url,assets` for each tag, into
   `pipeline/p13/timestamps/github_releases.json` (the coordinator's file on `main` holds HTTP 403 placeholders from
   its own refused attempt) and into section 7 below.

### B. OSF registration of the protocol files

Evidence produced: a frozen, read-only registration on the Open Science Framework with OSF's registration date, a
persistent `https://osf.io/<id>` URL and, if public, a DOI; it can be embargoed (OSF's help, as reported by a search
result, says up to four years; not opened from this session). Trade-offs: the record a scientific reviewer recognises
as a pre-registration, held by a party independent of GitHub; the content is whatever the owner uploads, so the reviewer
links it to the git commit only through the hashes (the manifests make that exact); the steps are manual and need an
OSF account; a registration cannot be edited after submission and a withdrawal leaves a public notice. Steps:

1. Export the exact blobs from the commits, so that the uploaded files hash to the manifest values:
   ```
   mkdir -p export/ece3bff export/691ca83 export/85eafbe
   for p in pipeline/PREREG_R13.md pipeline/R13.lock pipeline/TEST_LOOKS.jsonl pipeline/R13_DESIGN.md pipeline/p13_runs/draw_r13.json; do git show ece3bff:$p > export/ece3bff/$(basename $p); done
   for p in pipeline/AMENDMENT_RP13_1.md pipeline/gate_r13.py pipeline/R13.lock pipeline/LEDGER.jsonl; do git show 691ca83:$p > export/691ca83/$(basename $p); done
   git show 85eafbe:pipeline/AUDIT_PROMPT_R14.md > export/85eafbe/AUDIT_PROMPT_R14.md
   cp pipeline/p13/timestamps/*.json pipeline/TIMESTAMPS.md export/
   (cd export && sha256sum */* *.json)        # must reproduce section 3
   ```
2. On `https://osf.io`: create or reuse the FC-ABR project (the R14 preregistration draft in
   `pipeline/OSF_REGISTRATION_R14.md` uses the same project; this registration is a different, smaller one), upload
   the `export/` tree to the project's storage, open the project's Registrations tab, start a new registration with a
   minimal template (the open-ended one), and write in its summary: the repository URL, the three commit ids and tree
   ids, each manifest's sha256, the sentence "RP13 browser test running, no result (`<RP13: pending>`)", and that the
   registration freezes the record of a test logged on 2026-10-31 and amended on 2026-11-02 before any window was
   played. Choose public now or an embargo; submit.
3. Give the coordinator the registration URL, the DOI if any, and the registration date OSF shows, for section 7 and
   for the LEDGER (`{"event": "external_timestamp", "prereg": "PREREG_R13", ...}`).

### C. Zenodo deposit of the manifests

Evidence produced: a DOI and Zenodo's own record timestamps (the record's `created` field in
`https://zenodo.org/api/records/<id>`; the `publication_date` field is metadata the depositor types and is not the
evidence), files that cannot be changed after publishing (a change needs a new version with its own DOI). Trade-offs:
independent of GitHub, citable, permanent; a published record cannot be deleted by the depositor; a tiny deposit of
three JSON files and this document is enough and is independent of the full artifact deposit prepared in
`pipeline/zenodo.json` and `pipeline/ARTIFACT.md`, which waits for the package (the manifests can be added to that
deposit later as well, but the early small deposit is what gives the early date). Use `zenodo.org`, not the sandbox,
whose DOIs are not real. Steps:

1. Log in at `https://zenodo.org`, choose "New upload", add `pipeline/p13/timestamps/ece3bff.json`, `691ca83.json`,
   `85eafbe.json`, `github_commit_verification.json` and `pipeline/TIMESTAMPS.md` (optionally the `export/` tree of B).
2. Resource type "Other" (or the closest available), title "FC-ABR pre-registration manifests: RP13 look logged
   (ece3bff), Amendment RP13-1 (691ca83), R14 audit brief (85eafbe)", creator `<Owner>`, description listing the
   repository URL, the three commit and tree ids and each manifest's sha256, access public (or restricted or embargoed
   if preferred: the DOI and the record time exist either way). Publish.
3. Record the DOI and `created` time for section 7 (`curl -s https://zenodo.org/api/records/<id> | python3 -c
   "import json,sys; r=json.load(sys.stdin); print(r['doi'], r['created'])"`). If the GitHub-Zenodo integration is
   later enabled for the repository, each release of option A also becomes a Zenodo version automatically (the
   integration's requirements, such as repository visibility, were not checked from this session).

### D. Web-archive snapshot of the commit's pages, requested by the owner

Evidence produced: Wayback Machine captures `https://web.archive.org/web/<YYYYMMDDhhmmss>/<URL>` whose 14-digit UTC
capture time is the Internet Archive's clock; a capture of a **raw** file URL stores the original bytes, which a
reviewer hashes and compares with the manifest (the `id_` flag after the timestamp,
`https://web.archive.org/web/<ts>id_/<URL>`, returns the archived bytes without the archive's banner; check this on the
first capture). Trade-offs: free, immediate, well known, independent of GitHub; it needs **publicly readable URLs**,
and the repository and its mirror are private today, so the owner first decides between (i) making
`lFalcoNl/fc-abr-ml` public, which exposes everything on `main` including sealed rows as workers push them, and (ii)
pushing only the pre-registration history to a new public repository, which exposes nothing after the amendment:
`git push <public-repo-url> 691ca83f436bd35ab10c82ffe6a48db532106243:refs/heads/prereg-rp13` (commit ids are the
same in every copy, so an archived page of the public copy shows the same ids and content). Captures of GitHub's HTML
pages depend on GitHub's rendering and may later be excluded at a site owner's request, so record every capture URL in
section 7 and prefer raw URLs. Steps, with `<repo>` = `lFalcoNl/fc-abr-ml` or the public copy:

1. For each commit, open `https://web.archive.org/save/` followed by each URL (or enter the URL in the Save Page Now
   form at `https://web.archive.org/save`):
   - `https://github.com/<repo>/commit/<full sha>`
   - `https://github.com/<repo>/blob/<full sha>/<path>` for every path in the commit's manifest
   - `https://raw.githubusercontent.com/<repo>/<full sha>/<path>` for every path (byte-exact evidence)
   - the manifests themselves at the commit where the coordinator lands them:
     `https://raw.githubusercontent.com/<repo>/<that sha>/pipeline/p13/timestamps/<commit>.json`
2. Copy each resulting `https://web.archive.org/web/<ts>/...` URL into section 7.
3. Check one raw capture: `curl -sL https://web.archive.org/web/<ts>id_/https://raw.githubusercontent.com/<repo>/<sha>/pipeline/PREREG_R13.md | sha256sum`
   must print `f3267c4019ef9bf310451b583bca83d2fa55ae8febefb426c8e98acc2ae14714`.

### E. Optional extras (described in `pipeline/p13/timestamps/README.md` on `main`; not opened from this session)

OpenTimestamps (only the file's hash leaves the owner's machine; the `.ots` proof is anchored in the Bitcoin
blockchain after some hours and is committed next to the manifest), an RFC 3161 time-stamp token from a public TSA
(`openssl ts -query ... | curl ... ; openssl ts -verify ...`), and Software Heritage's "Save code now", which archives
a public git repository with its full history and gives each commit a persistent `swh:1:rev:<sha>` identifier (public
repository required, as in D). They add parties, not certainty about the order of events, which A to D already give.

## 5. How a reviewer verifies

1. Take the commit id from the external record (the tag of a release, the OSF or Zenodo description, the archived
   page) and the manifest file from the same record. Compute `sha256sum <manifest>` and compare with the value in the
   record (release description, deposit description, or the archived raw manifest).
2. Obtain the commit: `git clone https://github.com/lFalcoNl/fc-abr-ml.git` (or the public copy) and check
   `git cat-file -t <sha>` prints `commit` and `git rev-parse <sha>^{tree}` prints the manifest's `tree`.
3. Recompute each file: `git show <sha>:<path> | sha256sum` must equal the manifest's `sha256` for that path, and
   `git rev-parse <sha>:<path>` its `git_blob_sha1`; or run `python3 pipeline/prereg_manifest.py verify <manifest>`
   from the repository root (the `verify` list inside each manifest prints the same commands).
4. Read the files that were timestamped: `PREREG_R13.md` (the claim, the data rule, the execution rules),
   `TEST_LOOKS.jsonl`'s last line at ece3bff (the look logged before any window; it names the candidate hash, the
   lock hash and the draw hash), `AMENDMENT_RP13_1.md` and the last two LEDGER lines at 691ca83 (the amendment with 0
   rows played), and compare their statements with the final report and with the sealed shards' commit history on
   `main` (`git log --format='%H %cI %s' -- pipeline/p13_runs/sealed_rp13`).
5. Interpret: the earliest external time among the records is the time by which the protocol existed in this exact
   form. It must precede the first commit that adds RP13 rows and the commit that records the RP13 result
   (`<RP13: pending>`). GitHub's `verified_at` and push times (section 2) give the same order with finer resolution for
   a reviewer with repository access.

## 6. What the coordinating sessions were asked not to do

Anything that publishes was left to the owner's decision: pushing tags; creating or editing releases (an earlier
attempt by the coordinator was refused with HTTP 403 and was not retried here); OSF registrations; Zenodo deposits;
Wayback Machine, Software Heritage, OpenTimestamps or RFC 3161 requests; changing the repository's visibility; pushing
to a public copy. This session only read: local git objects, the GitHub API (commit verification, repository
metadata, tags, releases) and web search results. Everything written is local, under `pipeline/` on the branch
`claude/r14-audit`.

## 7. Record of external timestamps (the owner fills in; the coordinator commits)

| record | commit(s) | identifier (URL, DOI, tag) | time by the provider's clock (UTC) | what it contains |
|---|---|---|---|---|
| GitHub release on `prereg/rp13-logged` | ece3bff | `<not yet obtained>` | `<not yet obtained>` | manifest ece3bff.json as body and asset |
| GitHub release on `prereg/rp13-amend-1` | 691ca83 | `<not yet obtained>` | `<not yet obtained>` | manifest 691ca83.json as body and asset |
| GitHub release on `audit/r14-brief` | 85eafbe | `<not yet obtained>` | `<not yet obtained>` | manifest 85eafbe.json as body and asset |
| OSF registration | all three | `<not yet obtained>` | `<not yet obtained>` | exported blobs, manifests, this file |
| Zenodo record | all three | `<not yet obtained>` | `<not yet obtained>` | manifests, github_commit_verification.json, this file |
| Wayback Machine captures | each | `<not yet obtained>` | `<not yet obtained>` | commit page, blob pages, raw files, raw manifests |
| RP13 result commit (for the order check of section 5) | `<RP13: pending>` | `<RP13: pending>` | `<RP13: pending>` | `TEST_LOOKS.jsonl` result line |

## 8. References and what was verified

Verified from this session: the git objects of the three commits (local, read-only); the GitHub API answers quoted in
section 2 (`gh api`, read-only); the hashes of section 3 (recomputed twice, by the script and by `git show | sha256sum`,
and found equal to the coordinator's manifests on `main`). Not verified (hosts outside the session's network policy;
the URLs below appeared in web search results only and their pages were not opened; the owner checks each against the
live page before relying on a detail):

- GitHub Docs, "Managing releases in a repository": `https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository` [unverified]
- GitHub Docs, "Signing tags": `https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-tags` [unverified]
- GitHub Docs, REST API "Events" (retention of repository events): `https://docs.github.com/en/rest/activity/events` [unverified]
- OSF Help, "Start a Registration" / "Create Registrations": `https://help.osf.io/article/162-start-a-registration` [unverified]
- Zenodo Help, "Create new upload": `https://help.zenodo.org/docs/deposit/create-new-upload/` [unverified]
- Internet Archive Help, "Save Pages in the Wayback Machine": `https://help.archive.org/help/save-pages-in-the-wayback-machine/` [unverified]
- IETF RFC 3161, Time-Stamp Protocol: `https://datatracker.ietf.org/doc/html/rfc3161` [unverified]
- OpenTimestamps: `https://opentimestamps.org/` [unverified]
- Software Heritage, "Save code now": `https://archive.softwareheritage.org/save/` (a search result names `https://archive.softwareheritage.org/browse/origin/save/` as the current form) [unverified]
