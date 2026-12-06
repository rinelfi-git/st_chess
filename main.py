import pygame

LIGHT_SQUARE_COLOR = (240, 217, 181)
DARK_SQUARE_COLOR = (181, 136, 99)


def create_window() -> pygame.Surface:
	screen = pygame.display.set_mode((640, 640))
	pygame.display.set_caption("st_chess")
	return screen


def draw_board(screen: pygame.Surface) -> None:
	size = screen.get_width() // 8
	for row in range(8):
		for col in range(8):
			# case en haut à gauche (a8) claire
			color = LIGHT_SQUARE_COLOR if (row + col) % 2 == 0 else DARK_SQUARE_COLOR
			pygame.draw.rect(screen, color, (col * size, row * size, size, size))


def main():
	pygame.init()
	try:
		screen = create_window()
		clock = pygame.time.Clock()
		running = True
		while running:
			for event in pygame.event.get():
				if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
					running = False
			draw_board(screen)
			pygame.display.flip()
			clock.tick(60)
	finally:
		# libère la fenêtre et les ressources SDL, même après une exception
		pygame.quit()


if __name__ == "__main__":
	main()
