import enum
from typing import List, Optional

class ESide(enum.Enum):
    WHITE = 0
    BLACK = 1

class EChessmanType(enum.Enum):
    PAWN = 0
    KNIGHT = 1
    BISHOP = 2
    ROOK = 3
    QUEEN = 4
    KING = 5

class TChessField:
    def __init__(self, row: int, col: int):
        if not (1 <= row <= 8):
            raise ValueError("Row must be between 1 and 8")
        if not (1 <= col <= 8):
            raise ValueError("Column must be between 1 and 8")
        self._row = row
        self._col = col
        self._chessman: Optional['TChessman'] = None

    def getRow(self) -> int:
        return self._row

    def getCol(self) -> int:
        return self._col

    def getColStr(self) -> str:
        return chr(ord('a') + self._col - 1)

    def isBusy(self) -> Optional['TChessman']:
        return self._chessman

    def setChessman(self, chessman: 'TChessman'):
        self._chessman = chessman

    def removeChessman(self):
        self._chessman = None

    def __str__(self):
        return f"{self.getColStr()}{self._row}"

class TChessman:
    def __init__(self, chessman_type: EChessmanType, field: TChessField, side: ESide):
        self._chessman_type = chessman_type
        self.field = field
        self.side = side
        self.field.setChessman(self)

    @property
    def chessman_type(self) -> EChessmanType:
        return self._chessman_type

    @chessman_type.setter
    def chessman_type(self, value: EChessmanType):
        self._chessman_type = value

    def getPosition(self) -> TChessField:
        return self.field

    def goToPosition(self, target_field: TChessField, board: List[TChessField]) -> Optional['TChessMove']:
        if not self.is_valid_move(target_field, board):
            raise ValueError("Invalid move")

        captured_chessman = target_field.isBusy()
        move = TChessMove(self.field, target_field)
        move.captured_chessman = captured_chessman

        self.field.removeChessman()
        target_field.setChessman(self)
        self.field = target_field

        return move

    def is_valid_move(self, target_field: TChessField, board: List[TChessField]) -> bool:
        raise NotImplementedError

class TChessMove:
    def __init__(self, start_field: TChessField, end_field: TChessField):
        self.start_field = start_field
        self.end_field = end_field
        self.captured_chessman: Optional[TChessman] = None
        self.promoted_chessman: Optional[TChessman] = None
        self.is_en_passant = False
        self.is_castling = False

    def asString(self) -> str:
        if self.is_castling:
            if self.end_field.getCol() > self.start_field.getCol():
                return "O-O"
            else:
                return "O-O-O"
        
        move_str = f"{self.start_field}"
        if self.captured_chessman or self.is_en_passant:
            move_str += "x"
        
        move_str += f"{self.end_field}"

        if self.promoted_chessman:
            move_str += f"={self.promoted_chessman.chessman_type.name[0]}"
        
        return move_str

    def __repr__(self):
        return f"TChessMove({self.start_field}, {self.end_field})"
