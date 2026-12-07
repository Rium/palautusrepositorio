import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from index import parse
from player import Player


class QueryParserTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Player", "PHI", 9, 10)

    def test_parses_team_condition(self):
        self.assertTrue(parse("team = PHI").test(self.player))
        self.assertFalse(parse("team = EDM").test(self.player))

    def test_parses_at_least_condition(self):
        self.assertTrue(parse("assists >= 10").test(self.player))
        self.assertFalse(parse("assists >= 11").test(self.player))

    def test_parses_fewer_than_condition(self):
        self.assertTrue(parse("goals < 10").test(self.player))
        self.assertFalse(parse("goals < 9").test(self.player))

    def test_not_negates_the_next_condition(self):
        self.assertFalse(parse("not team = PHI").test(self.player))
        self.assertTrue(parse("not team = EDM").test(self.player))
        self.assertTrue(parse("not goals >= 10").test(self.player))
        self.assertFalse(parse("not goals >= 9").test(self.player))

    def test_and_requires_every_condition_to_match(self):
        matcher = parse("team = PHI and goals >= 9 and assists < 11")
        self.assertTrue(matcher.test(self.player))
        self.assertFalse(parse("team = PHI and goals >= 10").test(self.player))

    def test_not_and_condition_can_be_combined(self):
        self.assertTrue(parse("not team = EDM and goals < 10").test(self.player))
        self.assertFalse(parse("not team = PHI and goals < 10").test(self.player))
        player_at_boundary = Player("Player", "PHI", 10, 10)
        self.assertFalse(
            parse("not team = PHI and goals < 10").test(player_at_boundary)
        )

    def test_or_matches_when_any_alternative_matches(self):
        self.assertTrue(parse("team = EDM or goals >= 9").test(self.player))
        self.assertFalse(parse("team = EDM or goals >= 10").test(self.player))

    def test_and_binds_more_tightly_than_or(self):
        query = "team = PHI or goals >= 10 and assists < 10"
        self.assertTrue(parse(query).test(self.player))

    def test_parses_the_example_query(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        self.assertTrue(matcher.test(self.player))
        self.assertTrue(matcher.test(Player("Player", "EDM", 30, 20)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 0, 0)))

    def test_invalid_queries_raise_value_error(self):
        invalid_queries = (
            "",
            "team =",
            "goals > 10",
            "saves >= 1",
            "team = PHI and",
            "not",
            "team = PHI OR goals >= 10",
        )
        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

        with self.assertRaises(ValueError):
            parse(None)


if __name__ == "__main__":
    unittest.main()
