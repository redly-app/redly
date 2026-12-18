"""A funnel's drop-off: for each step, the share of the step before that reached it and how many were lost."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    """One step of a funnel: its name and how many people reached it."""

    name: str
    people: int


@dataclass(frozen=True)
class Row:
    """A step as the funnel reads it."""

    name: str
    people: int
    #: Share of the step before that reached this one (1.0 for the first step). None when the step before had nobody.
    of_previous: float | None
    #: People who reached the step before and not this one (0 for the first step).
    lost: int


@dataclass(frozen=True)
class Report:
    rows: tuple[Row, ...]
    #: The step that lost the most people, or None when nobody was lost.
    worst: Row | None
    #: Share of the first step that reached the last one. None for an empty funnel or an empty first step.
    overall: float | None


def analyse(steps: list[Step]) -> Report:
    """Reads a funnel. A step may not have more people than the one before it: such a funnel is not one path."""
    rows: list[Row] = []
    for i, step in enumerate(steps):
        if step.people < 0:
            raise ValueError(f"{step.name}: the number of people cannot be negative")
        if i == 0:
            rows.append(Row(step.name, step.people, 1.0, 0))
            continue
        before = steps[i - 1].people
        if step.people > before:
            raise ValueError(f"{step.name}: more people than the step before it ({step.people} > {before})")
        share = step.people / before if before else None
        rows.append(Row(step.name, step.people, share, before - step.people))
    losing = [r for r in rows[1:] if r.lost > 0]
    worst = max(losing, key=lambda r: r.lost) if losing else None
    overall = rows[-1].people / rows[0].people if rows and rows[0].people else None
    return Report(tuple(rows), worst, overall)
