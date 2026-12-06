from src.pieces.piece import ASSETS_DIR, PieceColor, Pawn, King, Queen, Rook, Bishop, Knight

class BlackPawn(Pawn):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_pawn.png"

class BlackKing(King):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_king.png"

class BlackQueen(Queen):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_queen.png"

class BlackRook(Rook):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_rook.png"

class BlackBishop(Bishop):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_bishop.png"

class BlackKnight(Knight):
	color = PieceColor.BLACK
	image = ASSETS_DIR / "black_knight.png"
