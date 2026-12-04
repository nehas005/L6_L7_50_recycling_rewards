"""Deterministic local checks used to prepare the evidence report."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from processor import collection_accepted, reward_points, slot_status


def old_reward_points(material, weight_kg, has_bonus):
    minimums = {"paper": 5, "plastic": 3, "metal": 2}
    if material not in minimums:
        raise ValueError("unknown material")
    if weight_kg < 0:
        raise ValueError("invalid weight")
    minimum = minimums[material]
    if has_bonus and material != "metal":
        minimum -= 1
    extra = weight_kg - minimum
    if extra <= 0:
        return 0
    rate = 12 if material == "metal" else 6
    if extra > 20:
        rate += 4 + (2 if material == "metal" else 0)
    return extra * rate


def old_collection_accepted(weight_kg, bags, is_hazardous):
    if is_hazardous:
        return weight_kg <= 5
    if weight_kg > 50:
        return False
    return bags <= 3


def old_slot_status(minutes_left, is_morning, is_holiday):
    cutoff = 20 if is_morning else 10
    if is_holiday:
        cutoff += 15
    if minutes_left >= cutoff:
        return "open"
    if minutes_left >= cutoff - 15:
        return "late"
    return "missed"


CASES = [
    ("NaN reward weight", lambda f: f("paper", float("nan"), False)),
    ("negative collection bags", lambda f: f(10, -1, False)),
    ("infinite slot minutes", lambda f: f(float("inf"), False, False)),
    ("list material", lambda f: f([], 10, False)),
]


def evaluate(label, functions):
    print(label)
    failed = 0
    for name, (func, args) in zip(
        ("reward_points", "collection_accepted", "slot_status", "reward_points"), functions
    ):
        try:
            value = func(*args)
            if name == "reward_points" and not (isinstance(value, (int, float)) and value >= 0):
                print(f"FAIL {name}: accepted malformed input -> {value}")
                failed += 1
            elif name == "collection_accepted" and value is True:
                print(f"FAIL {name}: accepted negative bag count -> {value}")
                failed += 1
            elif name == "slot_status" and value == "open":
                print(f"FAIL {name}: accepted infinite time -> {value}")
                failed += 1
            else:
                print(f"PASS {name}: {value}")
        except (ValueError, TypeError) as error:
            if label.startswith("Baseline") and isinstance(error, TypeError):
                print(f"FAIL {name}: crashed with {type(error).__name__}: {error}")
                failed += 1
            elif label.startswith("Fixed") and isinstance(error, ValueError):
                print(f"PASS {name}: rejected malformed input ({error})")
            else:
                print(f"FAIL {name}: unexpected {type(error).__name__}: {error}")
                failed += 1
    print(f"{len(CASES) - failed}/{len(CASES)} checks passed")
    return failed


def main():
    baseline = [
        (old_reward_points, ("paper", float("nan"), False)),
        (old_collection_accepted, (10, -1, False)),
        (old_slot_status, (float("inf"), False, False)),
        (old_reward_points, ([], 10, False)),
    ]
    fixed = [
        (reward_points, ("paper", float("nan"), False)),
        (collection_accepted, (10, -1, False)),
        (slot_status, (float("inf"), False, False)),
        (reward_points, ([], 10, False)),
    ]
    evaluate("Baseline reproduction (pre-fix behavior)", baseline)
    evaluate("Fixed input-validation checks", fixed)


if __name__ == "__main__":
    main()
