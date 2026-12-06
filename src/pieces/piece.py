from abc import ABC
from enum import StrEnum
from pathlib import Path
from typing import TYPE_CHECKING


if TYPE_CHECKING:
	from src.cell import Cell

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets" / "chess-pieces-png"

# (dx, dy) : y augmente vers le bas de l'écran
TOP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
TOP_LEFT = (-1, -1)
TOP_RIGHT = (1, -1)
DOWN_LEFT = (-1, 1)
DOWN_RIGHT = (1, 1)
# sauts en L du cavalier
JUMP = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))

class PieceColor(StrEnum):
	WHITE = "white"
	BLACK = "black"

class Piece(ABC):
	color: PieceColor
	directions: tuple[tuple[int, int], ...] = ()
	# la pièce glisse jusqu'au premier obstacle (dame, tour, fou)
	sliding = False

	def __init__(self, cell: Cell):
		# une pièce existe toujours sur une cellule
		cell.place(self)

	def possible_moves(self, cells: list[list[Cell]]) -> list[Cell]:
		moves = []
		for dx, dy in self.directions:
			x, y = self.cell.x + dx, self.cell.y + dy
			while 0 <= x < 8 and 0 <= y < 8:
				cell = cells[y][x]
				if cell.has_piece():
					# obstacle : jouable seulement si la pièce est adverse
					if cell.piece.color != self.color:
						moves.append(cell)
					break
				moves.append(cell)
				if not self.sliding:
					break
				x, y = x + dx, y + dy
		return moves

	def attack_points(self, cells: list[list[Cell]]) -> list[Cell]:
		# coups possibles qui prennent une pièce adverse
		return [cell for cell in self.possible_moves(cells) if cell.has_piece()]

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
		# le pion ne prend qu'en diagonale, sur une pièce adverse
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
	directions = (TOP, DOWN, LEFT, RIGHT, TOP_LEFT, TOP_RIGHT, DOWN_LEFT, DOWN_RIGHT)

class Queen(Piece):
	directions = (TOP, DOWN, LEFT, RIGHT, TOP_LEFT, TOP_RIGHT, DOWN_LEFT, DOWN_RIGHT)
	sliding = True

class Rook(Piece):
	directions = (TOP, DOWN, LEFT, RIGHT)
	sliding = True

class Bishop(Piece):
	directions = (TOP_LEFT, TOP_RIGHT, DOWN_LEFT, DOWN_RIGHT)
	sliding = True

class Knight(Piece):
	directions = JUMP
