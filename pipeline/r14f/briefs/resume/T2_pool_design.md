# T2: design the released-code comparator pool (owner rule) — DESIGN DOCUMENT ONLY

Read pipeline/r14f/briefs/resume/COMMON_R.md first. Tag: t2design. Output: pipeline/r14f/design_default_pool.md (+ a draft
pipeline/r14f/comparator_defaults14.draft.json). Change no other file.

Owner's rule (FABLE_R14_AUDIT_FIX_PROMPT.md section 7, DECISIONS 16:35Z/16:40Z): every registered comparator is the REAL-WORLD
RELEASED code, UNMODIFIED, at its PUBLISHED DEFAULTS, driven through ONE generic adapter that only connects I/O and timing and never
changes a decision. Abandonment = the comparator's own published default (dash.js AbandonRequestsRule for dash.js-family rules), not
our rule A1. Fugu = released Puffer/Fugu code; dash.js-family (BOLA, throughput/BBA-like, dynamic, abandonment) = dash.js's own code
and defaults; MPC/RobustMPC = the authors' released code where it exists, else the published algorithm at paper defaults, disclosed;
Pensieve = the authors' released model or it leaves the registered pool (our re-implementation becomes a disclosed descriptive arm).
"Comparator + ML trigger", stall-conservative and send-time arms are descriptive only. Parameters without a published default are
fixed before the draw and disclosed. The gate must enforce one build path from a committed defaults table citing each default's source.

Do, in this order, and write each as a section of the design doc:
1. AUDIT of the current pool, one row per arm of claim14.COMPARATORS (pipeline/claim14.py:61-64) plus the dj_* and
   descriptive arms of pipeline/from_findings14.py: file:line of the implementation (abr_v2/src/abr/policy/{classics,fugu,fugu13,
   pensieve,ttp_mpc,comparators8,realworld}.py, pipeline/specs13.py, specs8.py), what is released code vs ours (ports, re-implementations,
   re-trained models, our A1 abandonment, our parameters), and which published default each parameter departs from. Use the fairness
   findings of AUDIT_R14F.md (fairness-1..10, F-fairness-1..7) as evidence, cite them.
2. For each comparator, the RELEASED artefact and how it could run unmodified: (a) in the simulator (abr_v2/src/abr/eval/simulator.py,
   physics5.py; the comparator is asked one decision per chunk with buffer, throughput history, sizes; dash.js rules are ES modules
   inside dash.js — assess running them in Node v22 with a thin shim of dash.js's internal objects vs. running the whole dash.js player;
   Puffer's Fugu is C++ in github.com/StanfordSNR/puffer with its TTP model weights; MPC/RobustMPC: Pensieve's repo has the authors'
   mpc.py / rl_test; Pensieve: the released TF model), and (b) in the browser harness realplayer14 (player.html + control.py +
   decider.py: our fetch loop asks a Python policy for the next rung; a dash.js arm would need the real dash.js MSE player on the same
   mahimahi link and media, with the same measurement of stalls/startup/P.1203: assess what that costs and whether metrics stay
   comparable). FIRST check reachability: `npm view dashjs version`, `git ls-remote https://github.com/StanfordSNR/puffer`,
   `git ls-remote https://github.com/hongzimao/pensieve`, `pip download dashjs` is not a thing; record what is blocked. Do NOT clone
   or install anything yet (report commands instead).
3. The GENERIC ADAPTER: one interface (inputs: buffer_s, last chunks' bytes/durations, sizes ahead, time; output: rung and
   abandon decision), the same for every comparator; how each released code is wrapped without touching a decision; how parity is
   tested (replay a logged RP13/rp9 window through the released code and our port, count disagreements).
4. The DEFAULTS TABLE draft (JSON): per comparator every parameter, its published default, the source (file+line or paper+page or
   dash.js version+file), and whether it is "published default", "no published default, fixed before draw", or "harness-level
   (segment length, ladder)". Which dash.js version to pin.
5. EFFORT and RISK per comparator (hours, CPU, what could make metrics incomparable), a recommended registered pool for R14 under
   the rule (what is realistic before a freeze within ~2 days), what falls to descriptive, and the questions only the owner can
   answer (e.g. "dash.js throughput rule vs BBA as published: which is the 'BBA' comparator?", "Fugu without its server-side TCP_INFO?").
6. A short list of the code changes the implementer will make (files, functions), so a Sonnet agent can execute them.
Do not run simulations. Do not train anything. Read widely, cite precisely. Length: whatever it takes, but every row sourced.
