"""Portfolio sample: choose the next step after a call. Not production code."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Call:
    answered: bool
    booked: bool = False
    opted_out: bool = False
    attempts: int = 0


def next_step(call: Call, max_attempts: int = 3) -> str:
    if call.opted_out:
        return "stop"
    if call.booked:
        return "send_confirmation"
    if call.attempts >= max_attempts:
        return "hand_to_staff"
    return "send_follow_up" if call.answered else "call_back"


if __name__ == "__main__":
    assert next_step(Call(answered=True, booked=True)) == "send_confirmation"
    assert next_step(Call(answered=False)) == "call_back"
    assert next_step(Call(answered=True)) == "send_follow_up"
    assert next_step(Call(answered=False, attempts=3)) == "hand_to_staff"
    assert next_step(Call(answered=True, booked=True, opted_out=True)) == "stop"
    print("All checks passed")
