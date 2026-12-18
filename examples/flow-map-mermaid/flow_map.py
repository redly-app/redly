"""A map of screens and arrows rendered as a Mermaid flowchart, one group per flow."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Screen:
    id: str
    title: str
    #: The flow the screen belongs to (a group in the diagram).
    flow: str


@dataclass(frozen=True)
class Arrow:
    source: str
    target: str
    #: People who went from the source to the target, when known.
    people: int | None = None


def _label(text: str) -> str:
    """A label Mermaid reads as plain text: quotes and line breaks would end it."""
    return text.replace('"', "'").replace("\n", " ").strip()


def to_mermaid(screens: list[Screen], arrows: list[Arrow], direction: str = "LR") -> str:
    """The flowchart's text. Screens keep their order; flows appear in the order of their first screen."""
    if direction not in ("LR", "TB"):
        raise ValueError("direction is LR or TB")
    node = {s.id: f"s{i}" for i, s in enumerate(screens)}
    if len(node) != len(screens):
        raise ValueError("screen ids must be unique")
    flows: dict[str, list[Screen]] = {}
    for s in screens:
        flows.setdefault(s.flow, []).append(s)
    lines = [f"flowchart {direction}"]
    for g, (flow, members) in enumerate(flows.items()):
        lines.append(f'  subgraph g{g}["{_label(flow)}"]')
        lines.extend(f'    {node[s.id]}["{_label(s.title)}"]' for s in members)
        lines.append("  end")
    for a in arrows:
        if a.source not in node or a.target not in node:
            raise ValueError(f"an arrow names a screen that is not on the map: {a.source} -> {a.target}")
        link = f"-->|{a.people}|" if a.people is not None else "-->"
        lines.append(f"  {node[a.source]} {link} {node[a.target]}")
    return "\n".join(lines)
