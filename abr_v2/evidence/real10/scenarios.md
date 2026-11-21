# The 10 real scenarios (bandwidth-only difficulty; built before any controller ran)

| level | scenario | description | recordings | windows | train/val/test windows | outage share (< 300 kbit/s) | CoV | median kbit/s | index |
|---|---|---|---|---|---|---|---|---|---|
| easy | belgium_4g:car | car around Ghent, 4G LTE | 8 | 9 | 3/3/3 | 0.8% | 0.47 | 32101 | 0.33 |
| easy | belgium_4g:bus | bus in Ghent, 4G LTE | 11 | 17 | 12/4/1 | 0.9% | 0.54 | 28832 | 2.00 |
| medium | belgium_4g:tram | tram in Ghent, 4G LTE | 8 | 10 | 4/3/3 | 2.0% | 0.59 | 29574 | 3.00 |
| medium | ireland_5g:static | static user in Cork, commercial 5G (NSA) | 5 | 61 | 20/12/29 | 7.0% | 1.06 | 38357 | 5.00 |
| medium | norway_3g:bus | Oslo commuter bus, 3G HSDPA | 17 | 43 | 32/6/5 | 4.7% | 0.60 | 2012 | 5.00 |
| hard | norway_3g:train | regional train south of Oslo, 3G HSDPA | 5 | 36 | 17/7/12 | 11.1% | 0.67 | 1257 | 7.00 |
| hard | ireland_5g:driving | driving in Cork, commercial 5G (NSA) | 16 | 82 | 45/17/20 | 8.9% | 1.94 | 9214 | 7.33 |
| hard | norway_3g:ferry | Oslofjord ferry, 3G HSDPA, open water far from masts | 16 | 50 | 29/12/9 | 14.7% | 0.70 | 1527 | 7.67 |
| hard | norway_3g:metro | Oslo metro, 3G HSDPA, tunnels and station handovers | 17 | 42 | 28/8/6 | 34.5% | 0.80 | 682 | 9.33 |
| hard | norway_3g:car | car on Norwegian highways and roads, 3G HSDPA | 7 | 64 | 61/1/2 | 43.9% | 1.05 | 563 | 10.33 |
