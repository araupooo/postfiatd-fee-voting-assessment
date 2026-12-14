#!/usr/bin/env python3
"""Fee simulator [modelled on pinned fee-vote/load machinery].

Model: reference fee 10 drops; load factor scales fee quadratically
with load ratio above 1.0, capped at 100x; validator fee votes take
the median, bounded to [reference/10, reference*10] per round.
"""
import hashlib
import json
import statistics

REFERENCE = 10


def load_fee(load_ratio):
    factor = 1.0 if load_ratio <= 1 else min(100.0, load_ratio ** 2)
    return round(REFERENCE * factor), factor


def run(name, load_ratio, votes):
    fee, factor = load_fee(load_ratio)
    median_vote = statistics.median(votes) if votes else REFERENCE
    bounded = max(REFERENCE // 10, min(REFERENCE * 10, median_vote))
    state = f"fee={fee} load_factor={factor:.2f} median_vote={median_vote} bounded_vote={bounded}"
    digest = hashlib.sha256(json.dumps(
        {"case": name, "state": state}, sort_keys=True).encode()).hexdigest()
    print(f"case={name} load_ratio={load_ratio} votes={votes} "
          f"final_state={state} case_sha256={digest}")
    return state


if __name__ == "__main__":
    results = {
        "normal": run("normal", 0.5, [10, 10, 10]),
        "congestion": run("congestion", 3.0, [10, 20, 30]),
        "median-vote": run("median-vote", 1.0, [10, 12, 1000]),
        "fee-cap": run("fee-cap", 20.0, [10, 10, 10]),
    }
    expected = {
        "normal": "fee=10 load_factor=1.00 median_vote=10 bounded_vote=10",
        "congestion": "fee=90 load_factor=9.00 median_vote=20 bounded_vote=20",
        "median-vote": "fee=10 load_factor=1.00 median_vote=12 bounded_vote=12",
        "fee-cap": "fee=1000 load_factor=100.00 median_vote=10 bounded_vote=10",
    }
    ok = results == expected
    for k in sorted(results):
        print(f"result case={k} final={results[k]} expected={expected[k]}")
    print(f"simulator={'PASS' if ok else 'FAIL'}")
    raise SystemExit(0 if ok else 1)
