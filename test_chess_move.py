import unittest
from chess_engine.chess_classes import TChessField, TChessMove, TChessman, ESide, EChessmanType
from chess_engine.chess_pieces import Pawn, King

class TestTChessMove(unittest.TestCase):

    def setUp(self):
        self.field_a1 = TChessField(1, 1)
        self.field_b2 = TChessField(2, 2)
        self.field_h8 = TChessField(8, 8)

        self.pawn_white = Pawn(self.field_a1, ESide.WHITE)
        self.king_black = King(self.field_b2, ESide.BLACK)

    def test_move_string_representation(self):
        move = TChessMove(self.field_a1, self.field_h8)
        self.assertEqual(move.asString(), "a1h8")

    def test_move_string_representation_with_capture(self):
        move = TChessMove(self.field_a1, self.field_b2)
        move.captured_chessman = self.king_black
        self.assertEqual(move.asString(), "a1xb2")

    def test_move_repr(self):
        move = TChessMove(self.field_a1, self.field_b2)
        self.assertEqual(repr(move), "TChessMove(a1, b2)")

if __name__ == '__main__':
    unittest.main()