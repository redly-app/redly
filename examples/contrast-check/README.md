# Contrast check for design tokens

A product's colours usually live in design tokens: `text`, `background`, `primary`, `on-primary`. This example checks pairs of them against the WCAG 2 contrast ratios, so a text colour that is too faint on its background is found before a screen ships.

- AA for normal text: at least 4.5 to 1.
- AA for large text (18.66 px bold or 24 px and larger): at least 3 to 1.
- AAA for normal text: at least 7 to 1.

```python
from contrast import check, ratio

print(round(ratio("#1a1a1a", "#ffffff"), 2))   # 17.4
tokens = {"text": "#1a1a1a", "muted": "#9a9a9a", "background": "#ffffff"}
for finding in check(tokens, [("text", "background"), ("muted", "background")]):
    print(finding.text, finding.background, round(finding.ratio, 2), finding.level)
```

Run the tests with `python3 -m unittest`.
