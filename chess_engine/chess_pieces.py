from chess_engine.chess_classes import TChessField, TChessman, TChessMove, ESide, EChessmanType
from typing import List, Optional

class Pawn(TChessman):
    def __init__(self, field: TChessField, side: ESide):
        super().__init__(EChessmanType.PAWN, field, side)

    def is_valid_move(self, target_field: TChessField, board: List[TChessField]) -> bool:
        row_diff = target_field.getRow() - self.field.getRow()
        col_diff = abs(target_field.getCol() - self.field.getCol())

        # Прямой ход
        if col_diff == 0:
            if self.side == ESide.WHITE:
                if row_diff == 1 and target_field.isBusy() is None:
                    return True
                if row_diff == 2 and self.field.getRow() == 2 and target_field.isBusy() is None:
                    intermediate_row = self.field.getRow() + 1
                    intermediate_field = next((f for f in board if f.getRow() == intermediate_row and f.getCol() == self.field.getCol()), None)
                    if intermediate_field and intermediate_field.isBusy() is None:
                        return True
            elif self.side == ESide.BLACK:
                if row_diff == -1 and target_field.isBusy() is None:
                    return True
                if row_diff == -2 and self.field.getRow() == 7 and target_field.isBusy() is None:
                    intermediate_row = self.field.getRow() - 1
                    intermediate_field = next((f for f in board if f.getRow() == intermediate_row and f.getCol() == self.field.getCol()), None)
                    if intermediate_field and intermediate_field.isBusy() is None:
                        return True
        # Взятие
        elif col_diff == 1:
            if self.side == ESide.WHITE and row_diff == 1:
                return target_field.isBusy() is not None and target_field.isBusy().side != self.side
            elif self.side == ESide.BLACK and row_diff == -1:
                return target_field.isBusy() is not None and target_field.isBusy().side != self.side

        return False

    def goToPosition(self, target_field: TChessField, board: List[TChessField]) -> Optional[TChessMove]:
        if not self.is_valid_move(target_field, board):
            raise ValueError(f"Invalid move for Pawn")

        captured_chessman = target_field.isBusy()
        move = TChessMove(self.field, target_field)
        move.captured_chessman = captured_chessman

        target_field.setChessman(self)
        self.field.removeChessman()
        self.field = target_field

        # Превращение (упрощенно в Ферзя)
        if (self.side == ESide.WHITE and self.field.getRow() == 8) or \
           (self.side == ESide.BLACK and self.field.getRow() == 1):
            self.chessman_type = EChessmanType.QUEEN

        return move

class King(TChessman):
    def __init__(self, field: TChessField, side: ESide):
        super().__init__(EChessmanType.KING, field, side)

    def is_valid_move(self, target_field: TChessField, board: List[TChessField]) -> bool:
        row_diff = abs(target_field.getRow() - self.field.getRow())
        col_diff = abs(target_field.getCol() - self.field.getCol())

        if row_diff <= 1 and col_diff <= 1:
            target_piece = target_field.isBusy()
            if target_piece and target_piece.side == self.side:
                return False
            return True
        return False

    def goToPosition(self, target_field: TChessField, board: List[TChessField]) -> Optional[TChessMove]:
        if not self.is_valid_move(target_field, board):
            raise ValueError(f"Invalid move for King")

        captured_chessman = target_field.isBusy()
        move = TChessMove(self.field, target_field)
        move.captured_chessman = captured_chessman

        target_field.setChessman(self)
        self.field.removeChessman()
        self.field = target_field

        return move
