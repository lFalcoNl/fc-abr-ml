# RP9 media (Amendment 1)

The exact `realplayer/media` that RP9 plays from window 1000 on (`pipeline/AMENDMENT_RP9_1.md`). Its media digest is
`80af4d2ae93853e33537fcf1972de8d3459b5c11f50756341b721d832a922b9d`, as in `pipeline/RP9.lock`.
`realplayer/media.py` is not byte-reproducible (nondeterministic VP9 encode), so this copy is kept here.

Restore, from the repository root:

    cat realplayer/media_rp9_archive/media_rp9.tar.xz.part* | xz -dc | tar -C realplayer -xf -
    python pipeline/lock_rp9.py check        # RP9.lock OK

`SHA256SUMS` lists the parts and the whole archive.
