import re

from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, Not, HasFewerThan, All, Or


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = matchers

    def _with_matcher(self, matcher):
        return QueryBuilder(self._matchers + (matcher,))

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with_matcher(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with_matcher(HasFewerThan(value, attr))

    def all(self):
        return self._with_matcher(All())

    def not_(self, matcher):
        if isinstance(matcher, QueryBuilder):
            matcher = matcher.build()

        return self._with_matcher(Not(matcher))

    def one_of(self, *matchers):
        alternatives = tuple(
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        )
        return self._with_matcher(Or(*alternatives))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)


def _parse_condition(condition):
    negated = re.match(r"not\s+", condition)
    if negated:
        condition = condition[negated.end():]

    team_match = re.fullmatch(r"team\s*=\s*([A-Za-z0-9_-]+)", condition)
    if team_match:
        return "plays_in", (team_match.group(1),), bool(negated)

    stat_match = re.fullmatch(
        r"([A-Za-z_][A-Za-z0-9_]*)\s*(>=|<)\s*(-?\d+)",
        condition,
    )
    if not stat_match:
        raise ValueError(f"Invalid query condition: {condition!r}")

    attribute, operator, value = stat_match.groups()
    if attribute not in {"goals", "assists", "points"}:
        raise ValueError(f"Unsupported query attribute: {attribute!r}")

    method = "has_at_least" if operator == ">=" else "has_fewer_than"
    return method, (int(value), attribute), bool(negated)


def _append_condition(builder, condition):
    method, arguments, negated = _parse_condition(condition.strip())
    if not negated:
        return getattr(builder, method)(*arguments)

    condition_builder = getattr(QueryBuilder(), method)(*arguments)
    return builder.not_(condition_builder)


def parse(query):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string")

    alternatives = []
    for group in re.split(r"\s+or\s+", query.strip()):
        builder = QueryBuilder()
        for condition in re.split(r"\s+and\s+", group):
            builder = _append_condition(builder, condition)
        alternatives.append(builder)

    if len(alternatives) == 1:
        return alternatives[0].build()

    return QueryBuilder().one_of(*alternatives).build()


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher = parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()