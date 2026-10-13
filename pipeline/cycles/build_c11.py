import json, copy
c6 = json.load(open("pipeline/candidates/c6_dagger5.json")); c7 = json.load(open("pipeline/candidates/c7_dagger6.json")); c10 = json.load(open("pipeline/candidates/c10_dagger7_only.json"))
c11 = copy.deepcopy(c6)
c11["name"] = "c11_ens6710"
c11["description"] = ("c2's controller settings with a 15-member forecaster ensemble per seed: seed i uses c6's 5 nets (DAgger round 5, hidden 384), c7's 5 (round 6, hidden 512) and the 5 of round 7 (hidden 384, c10_dagger7_only), quantile averaged. All train-only.")
for a, b, c, s in zip(c6["seeds"], c7["seeds"], c10["seeds"], c11["seeds"]):
    s["forecaster_set"] = "+".join([a["forecaster_set"], b["forecaster_set"], c["forecaster_set"]])
    s["checkpoints"] = {**a["checkpoints"], **b["checkpoints"], **c["checkpoints"]}
    s["spec"]["net"] = a["spec"]["net"] + b["spec"]["net"] + c["spec"]["net"]
json.dump(c11, open("pipeline/candidates/c11_ens6710.json", "w"), indent=1)
print("c11 built")
