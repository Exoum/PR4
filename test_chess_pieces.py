import unittest
from chess_engine.chess_classes import TChessField, ESide, EChessmanType
from chess_engine.chess_pieces import Pawn, King

class TestChessPieces(unittest.TestCase):
    def setUp(self):
        self.board = []
        for row in range(1, 9):
            for col in range(1, 9):
                self.board.append(TChessField(row, col))

    def get_field(self, row, col):
        return next(f for f in self.board if f.getRow() == row and f.getCol() == col)

    def test_pawn_move_forward(self):
        field = self.get_field(2, 2)
        pawn = Pawn(field, ESide.WHITE)
        target = self.get_field(3, 2)
        
        self.assertTrue(pawn.is_valid_move(target, self.board))
        move = pawn.goToPosition(target, self.board)
        self.assertEqual(pawn.getPosition(), target)
        self.assertIsNone(move.captured_chessman)

    def test_pawn_double_move(self):
        field = self.get_field(2, 2)
        pawn = Pawn(field, ESide.WHITE)
        target = self.get_field(4, 2)
        self.assertTrue(pawn.is_valid_move(target, self.board))

    def test_pawn_invalid_move(self):
        field = self.get_field(2, 2)
        pawn = Pawn(field, ESide.WHITE)
        target = self.get_field(5, 2)
        self.assertFalse(pawn.is_valid_move(target, self.board))

    def test_pawn_capture(self):
        field = self.get_field(2, 2)
        pawn = Pawn(field, ESide.WHITE)
        enemy_field = self.get_field(3, 3)
        enemy_pawn = Pawn(enemy_field, ESide.BLACK)
        
        self.assertTrue(pawn.is_valid_move(enemy_field, self.board))
        move = pawn.goToPosition(enemy_field, self.board)
        self.assertEqual(move.captured_chessman, enemy_pawn)

    def test_pawn_promotion(self):
        field = self.get_field(7, 2)
        pawn = Pawn(field, ESide.WHITE)
        target = self.get_field(8, 2)
        
        pawn.goToPosition(target, self.board)
        self.assertEqual(pawn.chessman_type, EChessmanType.QUEEN)

    def test_king_move(self):
        field = self.get_field(4, 4)
        king = King(field, ESide.WHITE)
        target = self.get_field(5, 5)
        
        self.assertTrue(king.is_valid_move(target, self.board))
        king.goToPosition(target, self.board)
        self.assertEqual(king.getPosition(), target)

    def test_king_invalid_move(self):
        field = self.get_field(4, 4)
        king = King(field, ESide.WHITE)
        target = self.get_field(6, 6)
        self.assertFalse(king.is_valid_move(target, self.board))

    def test_king_capture(self):
        field = self.get_field(4, 4)
        king = King(field, ESide.WHITE)
        enemy_field = self.get_field(4, 5)
        enemy_pawn = Pawn(enemy_field, ESide.BLACK)
        
        self.assertTrue(king.is_valid_move(enemy_field, self.board))
        move = king.goToPosition(enemy_field, self.board)
        self.assertEqual(move.captured_chessman, enemy_pawn)

if __name__ == '__main__':
    unittest.main()