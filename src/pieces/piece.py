from abc import ABC, abstractmethod
from enum import StrEnum
from pathlib import Path

from src.utils.location import Location

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets" / "chess-pieces-png" / "color"

class PieceColor(StrEnum):
	WHITE = "white"
	BLACK = "black"

class Piece(ABC):
	color: PieceColor

	def __init__(self, location: Location):
		self.location = location
		self.possible_moves = []

	@abstractmethod
	def compute_possible_moves(self) -> list[Location]:
		pass

	def move(self, new_location: Location) -> Location:
		if new_location not in self.possible_moves:
			raise ValueError("Invalid move")
		self.location = new_location
		return self.location

class Pawn(Piece):
	def __init__(self, location: Location):
		super().__init__(location)
		self.first_move = True
	
	

class King(Piece):
	pass

class Queen(Piece):
	pass

class Rook(Piece):
	pass

class Bishop(Piece):
	pass

class Knight(Piece):
	pass
