# Funnel drop-off

A funnel is a list of steps in the order people go through them, with how many people reached each one. This example answers the three questions a product owner asks of it:

- What share of the people at each step go on to the next?
- How many are lost at each step?
- Which step loses the most people?

```python
from funnel import Step, analyse

steps = [Step("Welcome", 1000), Step("Sign up", 620), Step("Profile", 410), Step("First project", 380)]
report = analyse(steps)
print(report.worst.name)          # "Sign up"
print(report.rows[1].of_previous) # 0.62
print(report.overall)             # 0.38
```

The numbers are fictional. Run the tests with `python3 -m unittest`.
