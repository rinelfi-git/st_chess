from abc import ABC, abstractmethod
from enum import StrEnum
from pathlib import Path
from typing import TYPE_CHECKING


if TYPE_CHECKING:
	from src.cell import Cell

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets" / "chess-pieces-png"

class PieceColor(StrEnum):
	WHITE = "white"
	BLACK = "black"

class Piece(ABC):
	color: PieceColor

	def __init__(self, cell: Cell):
		# une pièce existe toujours sur une cellule
		cell.place(self)

	@abstractmethod
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		pass

	def move(self, new_cell: Cell) -> Cell:
		self.cell.piece = None
		new_cell.place(self)
		return new_cell

class Pawn(Piece):
	def __init__(self, cell: Cell):
		super().__init__(cell)
		self.first_move = True
		# les blancs montent (y diminue), les noirs descendent
		self.step = -1 if self.color == PieceColor.WHITE else 1

	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		x, y = self.cell.x, self.cell.y
		moves = []
		if not 0 <= y + self.step < 8:
			return moves
		if not cells[y + self.step][x].has_piece():
			moves.append(cells[y + self.step][x])
			if self.first_move and 0 <= y + 2 * self.step < 8 and not cells[y + 2 * self.step][x].has_piece():
				moves.append(cells[y + 2 * self.step][x])
		for dx in (-1, 1):
			if 0 <= x + dx < 8:
				target = cells[y + self.step][x + dx]
				if target.has_piece() and target.piece.color != self.color:
					moves.append(target)
		return moves

	def move(self, new_cell: Cell) -> Cell:
		moved = super().move(new_cell)
		self.first_move = False
		return moved
	
	

class King(Piece):
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Queen(Piece):
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Rook(Piece):
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Bishop(Piece):
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Knight(Piece):
	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []
