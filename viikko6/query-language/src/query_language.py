import re

from matchers import And, Not, Or
from query import QueryBuilder


_CLAUSE = re.compile(
    r"(?P<team>team\s*=\s*(?P<team_name>[A-Za-z0-9_-]+))"
    r"|(?P<comparison>(?P<attribute>[A-Za-z_][A-Za-z0-9_]*)\s*(?P<operator>>=|<)\s*(?P<number>\d+))"
)
_TOKEN = re.compile(
    r"\s*(?:(?P<operator>and|or|not)\b|(?P<clause>"
    r"team\s*=\s*[A-Za-z0-9_-]+"
    r"|[A-Za-z_][A-Za-z0-9_]*\s*(?:>=|<)\s*\d+))",
    re.IGNORECASE,
)


def _parse_clause(expression):
    match = _CLAUSE.fullmatch(expression.strip())
    if match is None:
        raise ValueError(f"Invalid query clause: {expression!r}")

    query = QueryBuilder()
    if match.group("team") is not None:
        return query.plays_in(match.group("team_name")).build()

    attribute = match.group("attribute")
    value = int(match.group("number"))
    if match.group("operator") == ">=":
        return query.has_at_least(value, attribute).build()
    return query.has_fewer_than(value, attribute).build()


def parse(expression):
    """Parse a query into a matcher; ``not`` binds before ``and`` before ``or``."""
    if not isinstance(expression, str):
        raise ValueError("Query must be a string")

    tokens = []
    position = 0
    while position < len(expression):
        if expression[position:].isspace():
            break
        match = _TOKEN.match(expression, position)
        if match is None:
            raise ValueError(f"Invalid query syntax at position {position}")
        tokens.append(match.group("operator") or match.group("clause"))
        position = match.end()

    if not tokens:
        raise ValueError("Query must not be empty")

    class Parser:
        def __init__(self, items):
            self.items = items
            self.position = 0

        def peek(self):
            if self.position == len(self.items):
                return None
            return self.items[self.position].lower()

        def consume(self):
            item = self.items[self.position]
            self.position += 1
            return item

        def parse_primary(self):
            if self.peek() == "not":
                self.consume()
                return Not(self.parse_primary())
            if self.peek() is None:
                raise ValueError("Expected a clause, got end of query")
            item = self.consume()
            if item.lower() in {"and", "or"}:
                raise ValueError(f"Expected a clause, got {item!r}")
            return _parse_clause(item)

        def parse_and(self):
            operands = [self.parse_primary()]
            while self.peek() == "and":
                self.consume()
                operands.append(self.parse_primary())
            return operands[0] if len(operands) == 1 else And(*operands)

        def parse_or(self):
            operands = [self.parse_and()]
            while self.peek() == "or":
                self.consume()
                operands.append(self.parse_and())
            return operands[0] if len(operands) == 1 else Or(*operands)

    parser = Parser(tokens)
    matcher = parser.parse_or()
    if parser.position != len(tokens):
        raise ValueError(f"Unexpected token: {tokens[parser.position]!r}")
    return matcher
