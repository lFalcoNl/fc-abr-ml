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

## Owner steps (the coordinating session cannot do these: tag pushes and release creation return 403 for this session type; TSAs, OpenTimestamps and OSF are blocked by the network policy; the repositories are private so the Wayback Machine cannot read them)

1. GitHub releases (server-side `created_at`), from your own machine in a clone of lFalcoNl/fc-abr-ml:
   `git fetch origin main && git tag -a prereg/rp13-logged ece3bff -m "RP13 look logged before any window" && git tag -a prereg/rp13-amend-1 691ca83 -m "Amendment RP13-1, 0 rows played" && git tag -a audit/r14-brief 85eafbe -m "audit brief before the audit" && git push origin prereg/rp13-logged prereg/rp13-amend-1 audit/r14-brief`
   then on github.com: Releases -> Draft a new release -> choose each tag -> paste the matching `manifest_<commit>.json` content as the body -> mark pre-release -> publish. Record the release URLs in `github_releases.json`.
2. OpenTimestamps (Bitcoin-anchored, only the hash leaves your machine): open https://opentimestamps.org, drop `manifest_all.json` (sha256 a8ced3eb9a6a1fab53ab8243ab9a1f9dd3ae8ba2afe91d24a6ae315ae0a1abb6 at commit 2cdf4f7), download `manifest_all.json.ots`, commit it into this directory.
3. Zenodo DOI (server timestamp): https://zenodo.org/uploads/new -> upload `manifest_all.json` (and optionally the three manifests), type "Other", title "FC-ABR pre-registration manifests (RP13 look, Amendment RP13-1, R14 audit brief)", restricted or open access as you prefer -> publish -> record the DOI here. Or store an API token named ZENODO_TOKEN in the environment's secrets and the coordinator deposits it from a new session.
4. Optional RFC 3161 token from your machine: `openssl ts -query -data manifest_all.json -sha256 -cert -out m.tsq && curl -H 'Content-Type: application/timestamp-query' --data-binary @m.tsq https://freetsa.org/tsr -o manifest_all.tsr` then `openssl ts -verify -data manifest_all.json -in manifest_all.tsr -CAfile cacert.pem -untrusted tsa.crt` (certificates from https://freetsa.org/files/).
