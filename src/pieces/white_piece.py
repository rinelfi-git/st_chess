from src.pieces.piece import ASSETS_DIR, PieceColor, Pawn, King, Queen, Rook, Bishop, Knight

class WhitePawn(Pawn):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-pawn-white.png"

class WhiteKing(King):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-king-white.png"

class WhiteQueen(Queen):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-queen-white.png"

class WhiteRook(Rook):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-rook-white.png"

class WhiteBishop(Bishop):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-bishop-white.png"

class WhiteKnight(Knight):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "chess-knight-white.png"
