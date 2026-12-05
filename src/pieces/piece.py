class Piece(ABC):
	def __init__(self, location: Location):
		self.location = location

	@abstractmethod
	def possible_moves(self) -> list[Location]:
		pass

	def move(self, new_location: Location) -> Location:
		if new_location not in self.possible_moves():
			raise ValueError("Invalid move")
		self.location = new_location
		return self.location