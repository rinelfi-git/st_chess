from src.pieces.piece import Piece
from src.utils.location import Location

LIGHT_SQUARE_COLOR = (240, 217, 181)
DARK_SQUARE_COLOR = (181, 136, 99)
TEAL_COLOR = (0, 128, 128)


class Cell:
	def __init__(self, location: Location, color: tuple[int, int, int]):
		self.location = location
		self.color = color
		self.active = False
		self.piece: Piece | None = None

	@property
	def current_color(self) -> tuple[int, int, int]:
		return TEAL_COLOR if self.active else self.color

	def toggle(self) -> None:
		self.active = not self.active

	def has_piece(self) -> bool:
		return self.piece is not None

	def place(self, piece: Piece) -> None:
		self.piece = piece
		piece.cell = self


def create_cells() -> list[list[Cell]]:
	# case en haut à gauche (a8) claire ; x = colonne, y = ligne depuis le haut
	return [[Cell(Location(x, y), LIGHT_SQUARE_COLOR if (x + y) % 2 == 0 else DARK_SQUARE_COLOR) for x in range(8)] for y in range(8)]
