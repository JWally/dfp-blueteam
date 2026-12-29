"""Offline, bounded sample of server events. No collection or enforcement."""
from collections import deque
from dataclasses import dataclass, replace
from itertools import groupby
from operator import attrgetter


@dataclass(frozen=True, slots=True)
class Event:
    at: int  # server seconds
    tenant: str
    action: str
    event_id: str  # stable across delivery retries of this step
    lane: str = ""
    step: int = 0  # contiguous within one lane, starting at 1
    client: str = ""
    transport: str = ""
    committed: bool = False
    account: str = ""
    handle: str = ""
    recipient: str = ""

    def __post_init__(self):
        if type(self.at) is not int or self.at < 0 or type(self.committed) is not bool:
            raise ValueError("Expected server seconds and an explicit commit state")
        if type(self.step) is not int or self.step < 0 or bool(self.lane) != (self.step > 0):
            raise ValueError("A lane requires a positive step and vice versa")
        for value in (self.tenant, self.action, self.event_id, self.lane, self.client,
                      self.transport, self.account, self.handle, self.recipient):
            if not isinstance(value, str) or value != value.strip():
                raise ValueError("Use normalized, opaque identifiers")
        if not (self.tenant and self.action and self.event_id):
            raise ValueError("Missing event scope")


def _change(previous, event):
    """Call once per ordered lane step. Incomplete pairs break a sequence."""
    if not event.client or not event.transport:
        previous.clear()
        return
    pair = (event.client, event.transport)
    if previous and previous[-1][0] + 1 != event.step:
        previous.clear()
    if previous and previous[-1][2] == pair:
        previous.pop()
        previous.append((event.step, event.at, pair))
        return
    reason = None
    if previous:
        client, transport = previous[-1][2]
        if client != pair[0] and transport != pair[1]:
            reason = "S2" if len(previous) == 2 and previous[0][2] == pair else "S1"
    previous.append((event.step, event.at, pair))
    return reason


def _unique(events):
    seen = {}
    for event in events:
        old = seen.get(event.event_id)
        if old is not None:
            if replace(event, at=old.at) != old:
                raise ValueError("Conflicting records for one event")
            continue
        seen[event.event_id] = event
        yield event


def review(events, *, seconds, breadth):
    """Return (tenant, action, event_id, reasons) for a small, complete batch."""
    if type(seconds) is not int or seconds <= 0 or type(breadth) is not int or breadth < 2:
        raise ValueError("Choose a positive window and at least two counterparts")
    results = []
    scope = attrgetter("tenant", "action")
    ordered = sorted(events, key=attrgetter("tenant", "action", "at", "step", "event_id"))
    for (tenant, action), group in groupby(ordered, key=scope):
        lanes = {}
        committed = deque()
        for e in _unique(group):
            cutoff = e.at - seconds  # window is (cutoff, now]
            reasons = []
            if e.lane:
                recent = lanes.setdefault(e.lane, deque(maxlen=2))
                if recent and e.step <= recent[-1][0]:
                    raise ValueError("Ambiguous order within one lane")
                while recent and recent[0][1] <= cutoff:
                    recent.popleft()
                change = _change(recent, e)
                if change:
                    reasons.append(change)
            if e.committed:
                while committed and committed[0].at <= cutoff:
                    committed.popleft()
                for code, pivot, peer in (("S3", "handle", "account"),
                                          ("S4", "account", "handle"),
                                          ("S5", "recipient", "account")):
                    key, value = getattr(e, pivot), getattr(e, peer)
                    if not key or not value:
                        continue
                    others = {getattr(old, peer) for old in committed
                              if getattr(old, pivot) == key and getattr(old, peer)}
                    if value not in others and len(others) == breadth - 1:
                        reasons.append(code)
                committed.append(e)
            if reasons:
                results.append((tenant, action, e.event_id, tuple(reasons)))
    return results


if __name__ == "__main__":
    sample = [
        Event(10, "t", "claim", "open", "lane", 1, "A", "X"),
        Event(20, "t", "claim", "check", "lane", 2, "B", "Y"),
        Event(30, "t", "claim", "finish", "lane", 3, "A", "X"),
        *(Event(40 + i, "t", "claim", f"grant-{i}", account=f"user-{i}",
                handle=f"handle-{i}", recipient="r", committed=True) for i in range(3)),
    ]
    for tenant, action, event_id, codes in review(sample, seconds=60, breadth=3):
        print(tenant, action, event_id, *codes)
