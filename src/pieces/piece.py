from abc import ABC, abstractmethod
from enum import StrEnum
from pathlib import Path
from typing import TYPE_CHECKING


if TYPE_CHECKING:
	from src.cell import Cell

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets" / "chess-pieces-png" / "color"

class PieceColor(StrEnum):
	WHITE = "white"
	BLACK = "black"

class Piece(ABC):
	color: PieceColor

	def __init__(self, cell: Cell):
		self.possible_moves: list[Cell] = []
		# une pièce existe toujours sur une cellule
		cell.place(self)

	@abstractmethod
	def compute_possible_moves(self) -> list[Cell]:
		pass

	def move(self, new_cell: Cell) -> Cell:
		if new_cell not in self.possible_moves:
			raise ValueError("Invalid move")
		self.cell.piece = None
		new_cell.place(self)
		return new_cell

class Pawn(Piece):
	def __init__(self, cell: Cell):
		super().__init__(cell)
		self.first_move = True

	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []
	
	

class King(Piece):
	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Queen(Piece):
	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Rook(Piece):
	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Bishop(Piece):
	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []

class Knight(Piece):
	def compute_possible_moves(self) -> list[Cell]:
		# shortcut: aucun coup calculé, à implémenter avec les règles de la pièce
		return []
