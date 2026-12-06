import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from player import Player
from query_language import parse


class ParseClauseTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Test Player", "NYR", 15, 12)

    def test_parses_team_clause(self):
        self.assertTrue(parse("team = NYR").test(self.player))
        self.assertFalse(parse("team = EDM").test(self.player))

    def test_parses_at_least_clause(self):
        self.assertTrue(parse("goals >= 15").test(self.player))
        self.assertFalse(parse("goals >= 16").test(self.player))

    def test_parses_fewer_than_clause(self):
        self.assertTrue(parse("assists < 13").test(self.player))
        self.assertFalse(parse("assists < 12").test(self.player))

    def test_parses_player_property(self):
        self.assertTrue(parse("points >= 27").test(self.player))

    def test_rejects_invalid_clause(self):
        with self.assertRaises(ValueError):
            parse("goals = 10")

    def test_combines_clauses_with_and_and_or(self):
        query = "team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50"
        self.assertTrue(parse(query).test(Player("PHI player", "PHI", 9, 10)))
        self.assertTrue(parse(query).test(Player("EDM player", "EDM", 30, 20)))
        self.assertFalse(parse(query).test(Player("Other player", "NYR", 30, 20)))

    def test_and_has_precedence_over_or(self):
        query = "team = PHI or team = EDM and goals >= 10"
        self.assertTrue(parse(query).test(Player("PHI player", "PHI", 0, 0)))
        self.assertFalse(parse(query).test(Player("EDM player", "EDM", 9, 0)))

    def test_not_has_precedence_over_and(self):
        query = "not team = PHI and goals >= 10"
        self.assertFalse(parse(query).test(Player("PHI player", "PHI", 15, 0)))
        self.assertTrue(parse(query).test(Player("NYR player", "NYR", 15, 0)))

    def test_rejects_incomplete_and_extra_tokens(self):
        for query in ("team = NYR and", "or goals >= 10", "team = NYR goals < 10"):
            with self.subTest(query=query), self.assertRaises(ValueError):
                parse(query)


if __name__ == "__main__":
    unittest.main()
