# A flow map as a Mermaid diagram

A product's screens and the arrows between them are a graph. This example turns such a map into a [Mermaid](https://mermaid.js.org) flowchart, which GitHub renders in Markdown, with each flow as a group and, when given, the number of people on each arrow.

```python
from flow_map import Arrow, Screen, to_mermaid

screens = [Screen("welcome", "Welcome", "Onboarding"), Screen("signup", "Sign up", "Onboarding"), Screen("home", "Home", "Main")]
arrows = [Arrow("welcome", "signup", 620), Arrow("signup", "home")]
print(to_mermaid(screens, arrows))
```

```mermaid
flowchart LR
  subgraph g0["Onboarding"]
    s0["Welcome"]
    s1["Sign up"]
  end
  subgraph g1["Main"]
    s2["Home"]
  end
  s0 -->|620| s1
  s1 --> s2
```

The numbers are fictional. Run the tests with `python3 -m unittest`.
