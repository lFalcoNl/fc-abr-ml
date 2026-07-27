# ABR v2

Professional rebuild of the learned adaptive-bitrate controller. See `ARCHITECTURE.md` for the design and
`DESIGN_REVIEW.md` for decisions. Honest scope: better than the three classics on aggregate QoE and
rebuffering and on anticipatable conditions, competitive-or-better vs a trained Pensieve; NOT winning every
scenario (information ceiling). Real numbers, causal, no leakage, scope disclosed.

## Install
```
python3.11 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
```

## Develop
```
make test        # unit + integration
make lint        # ruff + mypy
make all         # traces -> teacher -> dataset -> train -> export -> eval -> score
make repro       # reproduce the reported numbers
```

Layout: `src/abr/{config,data,features,model,policy,training,eval,export}`, tests in `tests/`.
