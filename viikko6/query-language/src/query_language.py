import re

from query import QueryBuilder


_CLAUSE = re.compile(
    r"(?P<team>team\s*=\s*(?P<team_name>[A-Za-z0-9_-]+))"
    r"|(?P<comparison>(?P<attribute>[A-Za-z_][A-Za-z0-9_]*)\s*(?P<operator>>=|<)\s*(?P<number>\d+))"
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
    """Parse one team or numeric comparison into a matcher."""
    if not isinstance(expression, str):
        raise ValueError("Query must be a string")
    return _parse_clause(expression)
