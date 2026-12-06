import pygame

from src.cell import Cell, create_cells
from src.pieces.black_piece import BlackBishop, BlackKing, BlackKnight, BlackPawn, BlackQueen, BlackRook
from src.pieces.white_piece import WhiteBishop, WhiteKing, WhiteKnight, WhitePawn, WhiteQueen, WhiteRook
from src.rendering import create_window, draw_board, get_cell_location

def create_pieces(cells: list[list[Cell]]) -> None:
	# noirs en haut (lignes 0-1), blancs en bas (lignes 6-7)
	black_back = [BlackRook, BlackKnight, BlackBishop, BlackQueen, BlackKing, BlackBishop, BlackKnight, BlackRook]
	white_back = [WhiteRook, WhiteKnight, WhiteBishop, WhiteQueen, WhiteKing, WhiteBishop, WhiteKnight, WhiteRook]
	for x in range(8):
		black_back[x](cells[0][x])
		BlackPawn(cells[1][x])
		WhitePawn(cells[6][x])
		white_back[x](cells[7][x])


def main():
	pygame.init()
	try:
		screen = create_window()
		clock = pygame.time.Clock()
		cells = create_cells()
		create_pieces(cells)
		running = True
		while running:
			for event in pygame.event.get():
				if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
					running = False
				elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
					location = get_cell_location(screen, event.pos)
					if location is not None:
						cells[location.y][location.x].toggle()
			draw_board(screen, cells)
			pygame.display.flip()
			clock.tick(60)
	finally:
		# libère la fenêtre et les ressources SDL, même après une exception
		pygame.quit()


if __name__ == "__main__":
	main()
