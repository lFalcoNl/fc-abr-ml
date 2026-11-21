import json, copy
c6 = json.load(open("pipeline/candidates/c6_dagger5.json")); c7 = json.load(open("pipeline/candidates/c7_dagger6.json")); c13 = json.load(open("pipeline/candidates/c13_dfl_only.json"))
c14 = copy.deepcopy(c6)
c14["name"] = "c14_ens67dfl"
c14["description"] = ("c2's controller settings with a 15-member forecaster ensemble per seed: seed i uses c6's 5 nets (DAgger round 5, hidden 384), c7's 5 (round 6, hidden 512) and the 5 decision-focused nets (cycle-6 bank, pinball weighted toward low quantiles and short horizons, c13_dfl_only), quantile averaged. All train-only.")
for a, b, c, s in zip(c6["seeds"], c7["seeds"], c13["seeds"], c14["seeds"]):
    s["forecaster_set"] = "+".join([a["forecaster_set"], b["forecaster_set"], c["forecaster_set"]])
    s["checkpoints"] = {**a["checkpoints"], **b["checkpoints"], **c["checkpoints"]}
    s["spec"]["net"] = a["spec"]["net"] + b["spec"]["net"] + c["spec"]["net"]
json.dump(c14, open("pipeline/candidates/c14_ens67dfl.json", "w"), indent=1)
print("c14 built")
