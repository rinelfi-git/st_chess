from src.pieces.piece import ASSETS_DIR, PieceColor, Pawn, King, Queen, Rook, Bishop, Knight

class BlackPawn(Pawn):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-pawn-black.png"

class BlackKing(King):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-king-black.png"

class BlackQueen(Queen):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-queen-black.png"

class BlackRook(Rook):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-rook-black.png"

class BlackBishop(Bishop):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-bishop-black.png"

class BlackKnight(Knight):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "chess-knight-black.png"
