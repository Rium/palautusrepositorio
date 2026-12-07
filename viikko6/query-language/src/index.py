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

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    query = QueryBuilder()

    matcher = (
        query
            .one_of(
            query.plays_in("PHI")
                .has_at_least(10, "assists")
                .has_fewer_than(10, "goals"),
            query.plays_in("EDM")
                .has_at_least(50, "points")
        )
        .build()
    )

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()