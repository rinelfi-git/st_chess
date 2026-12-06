from functools import cache
from pathlib import Path
from typing import TYPE_CHECKING

import pygame

from src.utils.location import Location

if TYPE_CHECKING:
	from src.cell import Cell
	from src.pieces.piece import Piece


def create_window() -> pygame.Surface:
	screen = pygame.display.set_mode((640, 640))
	pygame.display.set_caption("st_chess")
	return screen


@cache
def load_piece_image(path: Path, size: int) -> pygame.Surface:
	# chargée une seule fois par image et par taille, pas à chaque frame
	return pygame.transform.smoothscale(pygame.image.load(path), (size, size))


def draw_cell(screen: pygame.Surface, cell: Cell, size: int) -> None:
	pygame.draw.rect(screen, cell.current_color, (cell.location.x * size, cell.location.y * size, size, size))


def draw_piece(screen: pygame.Surface, piece: Piece, size: int) -> None:
	draw_cell(screen, piece.cell, size)
	piece_size = size // 2
	# image centrée dans la case
	offset = (size - piece_size) // 2
	screen.blit(load_piece_image(piece.image, piece_size), (piece.cell.location.x * size + offset, piece.cell.location.y * size + offset))


def draw_board(screen: pygame.Surface, cells: list[list[Cell]]) -> None:
	size = screen.get_width() // 8
	for row in cells:
		for cell in row:
			if cell.has_piece():
				draw_piece(screen, cell.piece, size)
			else:
				draw_cell(screen, cell, size)


def get_cell_location(screen: pygame.Surface, pos: tuple[int, int]) -> Location | None:
	size = screen.get_width() // 8
	x, y = pos[0] // size, pos[1] // size
	# hors échiquier : bande restante quand la largeur n'est pas un multiple de 8
	if x >= 8 or y >= 8:
		return None
	return Location(x, y)
