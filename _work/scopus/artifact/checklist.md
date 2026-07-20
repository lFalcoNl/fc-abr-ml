<!-- Scopus Ф7: deposit steps the USER performs. Prepared 2026-07-21.
These are actions requiring the user's account credentials, uploads, and DOI
minting; they are intentionally NOT automated. Style: no em dashes. -->

# Artifact deposit checklist (user actions)

This checklist is for you to run. Account creation, file uploads, and DOI minting need your credentials and your decision, so they are not automated here. Everything is prepared: `MANIFEST.md` (inventory + hashes) and `zenodo_description.md` (ready-to-paste record text) are in this folder.

## Phase 0: wait for the campaign, then finalize evidence

- [ ] **Let the five-controller campaign finish.** `_work/scopus/campaign/results/` is empty until it completes (about a 14 h full run; the four headline seeds finish first). Do not deposit an empty results dir.
- [ ] **Emit the campaign tables:** run the analyzer from `_work/scopus/campaign/PROVENANCE.md` section 5 to produce `campaign_results.json` and `campaign_table.md`.
- [ ] **Fill the manuscript `[[PENDING]]` markers** in `_work/scopus/manuscript/scopus_draft_v1.md` (Section 6.2: the n=80 five-controller table, the advanced-vs-Pensieve Wilcoxon at both mu, the reproduction-drift and deadline-0-trip confirmations). There are 5 PENDING sites; grep `PENDING` to find them.

## Phase 1: assemble the upload bundle

- [ ] **Generate directory checksums** (do this at deposit time so hashes are current):
  ```bash
  for d in backend/heldout_isolated backend/heldout_isolated_ext _work/eval_ext5_merged \
           _work/scopus/ablation/results _work/scopus/campaign/results; do
    find "$d" -type f -exec shasum -a 256 {} + > "${d//\//_}.SHA256SUMS"
  done
  ```
- [ ] **Hash the frozen image tarball** (deferred in prep; 7.45 GB):
  ```bash
  shasum -a 256 _work/isolated_runner_image_20260623.tar
  ```
- [ ] **Export the two FROM-frozen Docker images to tarballs** (they live only in the daemon):
  ```bash
  docker save adaptivemlstreaming-pensieve-runner:latest | gzip > campaign_image_f6a24aa702ce.tar.gz
  docker save adaptivemlstreaming-ablation-runner:latest | gzip > ablation_image_965b3be79bc0.tar.gz
  shasum -a 256 campaign_image_*.tar.gz ablation_image_*.tar.gz
  ```
- [ ] **Build the code archive** excluding heavy/derived paths:
  ```bash
  git archive --format=tar.gz -o artifact_code.tar.gz HEAD   # if a commit exists; else tar with --exclude node_modules
  ```
  Exclude `node_modules/` and the multi-GB image tarballs from this archive; host the images as separate large-file assets.

## Phase 2: create the record (Zenodo or OSF)

- [ ] **Create the account / sign in** to Zenodo (or OSF). (Account creation and sign-in are yours to perform.)
- [ ] **New upload** and **Reserve DOI** immediately (Zenodo: "Reserve DOI"), so you can paste the DOI into the manuscripts before submission.
- [ ] **Paste the record text** from `zenodo_description.md` (title, description, methodology, file list, keywords).
- [ ] **Fill the placeholders:** author name, affiliation/institution/department, ORCID; and the related-identifier DOIs once the papers are assigned.
- [ ] **Set licenses:** Data = CC-BY-4.0, Code = MIT (state both in the description).
- [ ] **Upload the assets:** the code archive, the three image tarballs (frozen + campaign + ablation), the evidence directories (or a single zipped `evidence/` with its `SHA256SUMS`), the feasibility package, and `MANIFEST.md`.
- [ ] **Attach `MANIFEST.md`** as a top-level file so reviewers can verify hashes.

## Phase 3: publish and back-reference

- [ ] **Publish** the record (this mints the DOI from the reserved one).
- [ ] **Paste the DOI into the Data Availability statement** of:
  - [ ] `_work/scopus/manuscript/scopus_draft_v1.md` (replace the `[[PENDING: ... DOI ...]]` in the Data Availability section);
  - [ ] the companion `_work/new_paper_draft.md`;
  - [ ] the Herald KhNU article and the Scopus/IEEE twins, if you want a single shared artifact DOI across all venues.
- [ ] **Add the git remote** and push the public repository (currently none exists), then cite the repo URL alongside the DOI.

## Blocked on you (cannot be done for you)

- Account creation and sign-in (Zenodo/OSF).
- Minting/publishing the DOI (irreversible publish action).
- ORCID, institution, affiliation, and author-name entry.
- Creating the git remote and public repository (needs your credentials).
- Paying any submission/DOI fee.

## Sanity gate before you publish

- [ ] The record contains no `[USER-FILL]` or `[[PENDING]]` leftovers.
- [ ] Every file in `MANIFEST.md` is either uploaded or explained.
- [ ] The trained-Pensieve honesty note ("re-implementation, not the released weights; competence not generalization") is present in the description.
- [ ] Licenses are stated (CC-BY-4.0 data / MIT code).
- [ ] The campaign results are included (not the empty pre-run dir).
