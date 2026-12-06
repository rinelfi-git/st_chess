from src.cell import Cell, create_cells
from src.pieces.piece import Piece


class Board:
	def __init__(self):
		self.cells = create_cells()
		self.selected: Cell | None = None

	def cell_at(self, x: int, y: int) -> Cell:
		return self.cells[y][x]

	def compute_possible_moves(self, piece: Piece) -> list[Cell]:
		piece.possible_moves = piece.compute_possible_moves(self.cells)
		return piece.possible_moves

	def move(self, piece: Piece, cell: Cell) -> None:
		if cell not in piece.possible_moves:
			raise ValueError("Invalid move")
		if cell.has_piece():
			if cell.piece.color == piece.color:
				raise ValueError("Invalid move")
			# élimination : la pièce adverse n'existe plus
			cell.piece = None
		piece.move(cell)

	def select(self, cell: Cell) -> None:
		for row in self.cells:
			for other in row:
				other.active = False
		if self.selected is not None and self.selected.has_piece() and cell in self.selected.piece.possible_moves:
			self.move(self.selected.piece, cell)
			self.selected = None
			return
		self.selected = cell
		cell.active = True
		if cell.has_piece():
			for move in self.compute_possible_moves(cell.piece):
				move.active = True
