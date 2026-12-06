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


if __name__ == "__main__":
    unittest.main()
