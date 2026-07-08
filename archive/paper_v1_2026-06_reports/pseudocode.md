# Pseudocode

## JSON result parsing

```text
for each result_file in mapped_source_directories:
    json = parse(result_file)
    metadata = json.metadata
    summary = json.summary
    timeline = json.results
    extract algorithm, trace, seed, difficulty
    compute aggregate QoE, bitrate, buffer, stalls, switches
    compute delivered and target bitrate distributions
    store one auditable run record
```

## QoE calculation

```text
for each sample t:
    quality_reward = utility(selected_bitrate_t)
    buffer_reward = buffer_health(buffer_t)
    stall_penalty = stall_event_penalty + stall_duration_penalty
    switch_penalty = smoothness_weight * abs(bitrate_t - bitrate_{t-1})
    pressure_penalty = max(0, bitrate_t / throughput_t - 1)
    underuse_penalty = indicator(min_bitrate_selected and higher_safe_action_exists)
    qoe_t = bounded_score(quality_reward + buffer_reward - penalties)
session_qoe = mean_or_final_aggregate(qoe_t)
```

## Proposed QoE Aware ML ABR decision process

```text
observe causal telemetry at time t
build normalized feature vector
append to LSTM window, allowing partial-window inference during startup
for each candidate bitrate action:
    estimate expected QoE/action value
    estimate stall and pressure risk
    combine model score with causal safety constraints
select the highest action whose risk-adjusted score is best
emit target bitrate and log delivered bitrate separately
```

## Decision window selection

```text
for each Proposed QoE Aware ML ABR run:
    compute largest throughput drop
    compute strongest recovery after recent drop
    compute lowest buffer sample
    compute highest stable throughput window
    compute largest per-second QoE margin over best classic
select windows by objective maximum score
record trace, seed, center second, start/end, and reason
```

## Bitrate distribution validation

```text
for each algorithm:
    count delivered bitrate samples at each representation
    count target bitrate samples at each representation
    report 707 share, average bitrate, median bitrate
    flag suspicious minimum-bitrate dominance for interpretation
```

## Result aggregation

```text
group runs by algorithm, trace, difficulty, and seed
average QoE, bitrate, stall duration, buffer stability, and switching
compute Proposed QoE Aware ML ABR improvement versus best classic ABR
write tables, charts, provenance, and paper artifacts
```

## Data cleaning and quarantine logic

```text
for each JSON file:
    parse syntax
    identify algorithm, scenario, seed, and timeline
    validate QoE range, duration, buffer, bitrate ladder, stall duration, and throughput
    detect duplicate algorithm/scenario/seed files
    if any objective rule fails:
        copy file to quarantined_results
        exclude file from charts and tables
    else:
        include file and preserve provenance
```

## Pentagon metric normalization

```text
QoE score = normalize_high(mean QoE)
Stall avoidance = normalize_low(stall duration + 3 * stall events)
Bitrate efficiency = normalize_high(mean bitrate adjusted by non-707 share)
Buffer stability = normalize_low(buffer standard deviation)
Smooth adaptation = normalize_low(switch count)
```
