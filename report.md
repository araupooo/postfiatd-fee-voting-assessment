# Postfiatd fee-voting and load-scaling assessment

Pinned postfiatorg/postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`.
[source]/[modelled] labels.

## Inventory [source]

| Element | Evidence |
|---|---|
| FeeVote manager: local preference in validation, cast vote from parent validations | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/misc/FeeVote.h#L31-L57 |
| LoadFeeTrack class, local/cluster loaded checks | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/misc/LoadFeeTrack.h#L44-L133 |
| scaleFeeLoad implementation + overflow guard | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/misc/detail/LoadFeeTrack.cpp#L84-L108 |

## Simulator [modelled]

Reference fee 10, quadratic load scaling capped 100x, median vote
bounded per round. Cases: normal fee=10, congestion (3x load)
fee=90, median-vote (outlier 1000 ignored, median 12), fee-cap
(20x load capped at 100x, fee=1000).

## Findings

1. **MEDIUM** [modelled] Quadratic escalation prices out small users
   fast under congestion; cap prevents unbounded fees but 100x is
   still exclusionary.
2. **MEDIUM** [source] Fee changes ride validator voting in
   validations (FeeVote.h) — slow, governance-bound response to
   fee-market shocks.
3. **LOW** [modelled] Median vote is outlier-resistant (1000 vote
   does not move median), good property to preserve.
4. **LOW** [source] scaleFeeLoad has explicit overflow guard —
   positive.

Remediation: publish fee-vote dashboards, alert on load factor,
document fee-cap behaviour for wallet/agent fee estimation.

Claim index: inventory→permalinks, cases→evidence/sim.log,
digests→evidence/SHA256SUMS.
