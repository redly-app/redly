"""WCAG 2 contrast ratios for pairs of design tokens."""

from __future__ import annotations

from dataclasses import dataclass


def _channel(value: int) -> float:
    c = value / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _rgb(colour: str) -> tuple[int, int, int]:
    text = colour.strip().lstrip("#")
    if len(text) == 3:
        text = "".join(ch * 2 for ch in text)
    if len(text) != 6:
        raise ValueError(f"not a hex colour: {colour}")
    try:
        return int(text[0:2], 16), int(text[2:4], 16), int(text[4:6], 16)
    except ValueError as error:
        raise ValueError(f"not a hex colour: {colour}") from error


def luminance(colour: str) -> float:
    """Relative luminance of an sRGB hex colour (WCAG 2)."""
    r, g, b = _rgb(colour)
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def ratio(a: str, b: str) -> float:
    """The contrast ratio of two colours, from 1 (the same) to 21 (black on white)."""
    la, lb = luminance(a), luminance(b)
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


def level(value: float, large_text: bool = False) -> str:
    """AAA, AA or fail, for normal or large text."""
    aa, aaa = (3.0, 4.5) if large_text else (4.5, 7.0)
    return "AAA" if value >= aaa else "AA" if value >= aa else "fail"


@dataclass(frozen=True)
class Finding:
    text: str
    background: str
    ratio: float
    level: str


def check(tokens: dict[str, str], pairs: list[tuple[str, str]], large_text: bool = False) -> list[Finding]:
    """Each (text token, background token) pair with its ratio and level."""
    findings = []
    for text, background in pairs:
        if text not in tokens or background not in tokens:
            raise KeyError(f"no such token: {text if text not in tokens else background}")
        value = ratio(tokens[text], tokens[background])
        findings.append(Finding(text, background, value, level(value, large_text)))
    return findings
