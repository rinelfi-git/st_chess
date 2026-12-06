from src.pieces.piece import ASSETS_DIR, PieceColor, Pawn, King, Queen, Rook, Bishop, Knight

class WhitePawn(Pawn):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_pawn.png"

class WhiteKing(King):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_king.png"

class WhiteQueen(Queen):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_queen.png"

class WhiteRook(Rook):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_rook.png"

class WhiteBishop(Bishop):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_bishop.png"

class WhiteKnight(Knight):
	color = PieceColor.WHITE
	image = ASSETS_DIR / "white_knight.png"
