# Query language

The query language turns a text expression into a matcher that can be used with
the existing player statistics code. The public entry point is `parse()` in
`src/query_language.py`.

## Syntax

A query consists of one or more clauses joined by the boolean operators `not`,
`and`, and `or`:

| Clause | Meaning | Example |
| --- | --- | --- |
| `team = TEAM` | Player belongs to the named team | `team = NYR` |
| `attribute >= number` | Player's attribute is at least the number | `goals >= 10` |
| `attribute < number` | Player's attribute is less than the number | `assists < 20` |
| `not query` | Negates the following clause | `not team = EDM` |
| `query and query` | Both sides must match | `team = NYR and goals >= 10` |
| `query or query` | Either side must match | `team = NYR or team = EDM` |

`and` binds more tightly than `or`, and `not` binds most tightly. The boolean
keywords are case-insensitive. Team names are compared exactly as written;
attribute names refer to player properties, such as `goals`, `assists`, or
`points`. Numeric values are non-negative integers.

Parentheses and other comparison operators are not supported. Invalid or
incomplete expressions raise `ValueError` when parsed. For example:

```python
from query_language import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
matches_player = matcher.test(player)
```

The example can also express alternatives with different conditions:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

## How it is implemented

`parse()` first tokenizes the input into boolean operators and complete clause
tokens. The recursive-descent parser then processes `not`, groups `and`
expressions, and finally groups `or` expressions. This structure implements
the language's precedence without needing parentheses.

```mermaid
flowchart TD
    A[Query string] --> B[Tokenizer]
    B --> C[Recursive-descent parser]
    C --> D[Clause parser]
    D --> E[QueryBuilder]
    E --> F[Existing matcher]
    C --> G[Not / And / Or matchers]
    F --> H[Combined matcher]
    G --> H
```

Each clause is translated using the existing `QueryBuilder`: team clauses use
`plays_in`, `>=` clauses use `has_at_least`, and `<` clauses use
`has_fewer_than`. Boolean expressions are composed directly with the existing
`Not`, `And`, and `Or` matcher classes. The result exposes `test(player)` and
can be passed anywhere an existing matcher is expected.

The parser's precedence is:

```mermaid
flowchart TD
    CLAUSE[team or attribute comparison] --> NOT[not]
    NOT --> AND[and]
    AND --> OR[or]
```
