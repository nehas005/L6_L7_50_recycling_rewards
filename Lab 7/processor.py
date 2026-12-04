"""Input-safe recycling rewards processor for Lab 7 fuzz testing."""

import math
from numbers import Real


MIN_KG = {"paper": 5, "plastic": 3, "metal": 2}


def _finite_nonnegative_number(value, name):
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite non-negative number")
    if (isinstance(value, float) and not math.isfinite(value)) or value < 0:
        raise ValueError(f"{name} must be a finite non-negative number")


def reward_points(material, weight_kg, has_bonus):
    """Return reward points, rejecting malformed material and weight values."""
    if not isinstance(material, str) or material not in MIN_KG:
        raise ValueError("unknown material")
    _finite_nonnegative_number(weight_kg, "weight_kg")
    if not isinstance(has_bonus, bool):
        raise ValueError("has_bonus must be a boolean")

    minimum = MIN_KG[material]
    if has_bonus and material != "metal":
        minimum -= 1
    extra = weight_kg - minimum
    if extra <= 0:
        return 0
    rate = 12 if material == "metal" else 6
    if extra > 20:
        rate += 4 + (2 if material == "metal" else 0)
    return extra * rate


def collection_accepted(weight_kg, bags, is_hazardous):
    """Return whether a collection meets limits; malformed inputs are rejected."""
    _finite_nonnegative_number(weight_kg, "weight_kg")
    if isinstance(bags, bool) or not isinstance(bags, int) or bags < 0:
        raise ValueError("bags must be a non-negative integer")
    if not isinstance(is_hazardous, bool):
        raise ValueError("is_hazardous must be a boolean")
    if is_hazardous:
        return weight_kg <= 5
    if weight_kg > 50:
        return False
    return bags <= 3


def slot_status(minutes_left, is_morning, is_holiday):
    """Classify a pickup slot for valid, finite minutes and boolean flags."""
    _finite_nonnegative_number(minutes_left, "minutes_left")
    if not isinstance(is_morning, bool) or not isinstance(is_holiday, bool):
        raise ValueError("schedule flags must be booleans")
    cutoff = 20 if is_morning else 10
    if is_holiday:
        cutoff += 15
    if minutes_left >= cutoff:
        return "open"
    if minutes_left >= cutoff - 15:
        return "late"
    return "missed"


if __name__ == "__main__":
    print("Recycling Rewards Processor - validated examples")
    print(f"Paper rewards (12 kg, bonus): {reward_points('paper', 12, True)}")
    print(f"Standard collection accepted: {collection_accepted(20, 2, False)}")
    print(f"Morning pickup slot (25 min, holiday): {slot_status(25, True, True)}")
    for label, operation in (
        ("NaN weight", lambda: reward_points("paper", float("nan"), False)),
        ("Negative bags", lambda: collection_accepted(10, -1, False)),
        ("Infinite minutes", lambda: slot_status(float("inf"), False, False)),
    ):
        try:
            operation()
        except ValueError as error:
            print(f"Rejected {label}: {error}")
