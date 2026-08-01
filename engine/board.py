class Board:
    """
    Build order for a smoother mental model:
    1. Store board state
    2. Load/reset a position
    3. Read squares/pieces cleanly
    4. Detect attacks/check
    5. Make and undo moves
    6. Generate legal moves
    """
    # Create empty board state.
    def __init__(self):
        self.piece_bitboards = {}

        self.all_occupancy = 0
        self.white_occupancy = 0
        self.black_occupancy = 0

        self.side_to_move = "white"
        self.castling_rights = {}
        self.en_passant_square = None
        self.halfmove_clock = 0
        self.fullmove_number = 1
        self.history = []

        self.reset()

    # Starting position of chess
    def _init_piece_bitboards(self) -> dict[str, int]:
        """
        Return piece bitboards for the standard starting position.

        Bit numbering:

        56 57 58 59 60 61 62 63
        48 49 50 51 52 53 54 55
        40 41 42 43 44 45 46 47
        32 33 34 35 36 37 38 39
        24 25 26 27 28 29 30 31
        16 17 18 19 20 21 22 23
         8  9 10 11 12 13 14 15
         0  1  2  3  4  5  6  7

         a  b  c  d  e  f  g  h
        """

        return {
            # White
            # Bit manipulation, shift the active bit to the ith idx (square) on the board
            "white_king": 1 << 4,       # e1
            "white_queen": 1 << 3,      # d1

            "white_rook":
                (1 << 0) | (1 << 7),    # a1 h1

            "white_bishop":
                (1 << 2) | (1 << 5),    # c1 f1

            "white_knight":
                (1 << 1) | (1 << 6),    # b1 g1

            "white_pawn":
                (1 << 8)  |
                (1 << 9)  |
                (1 << 10) |
                (1 << 11) |
                (1 << 12) |
                (1 << 13) |
                (1 << 14) |
                (1 << 15),

            # Black
            "black_king": 1 << 60,      # e8
            "black_queen": 1 << 59,     # d8

            "black_rook":
                (1 << 56) | (1 << 63),  # a8 h8

            "black_bishop":
                (1 << 58) | (1 << 61),  # c8 f8

            "black_knight":
                (1 << 57) | (1 << 62),  # b8 g8

            "black_pawn":
                (1 << 48) |
                (1 << 49) |
                (1 << 50) |
                (1 << 51) |
                (1 << 52) |
                (1 << 53) |
                (1 << 54) |
                (1 << 55),
        }        

    # Update the cache, after a move, capture, reset etc.
    def _refresh_occupancy(self):
        self.white_occupancy = (
            self.piece_bitboards["white_king"] |
            self.piece_bitboards["white_queen"] |
            self.piece_bitboards["white_rook"] |
            self.piece_bitboards["white_bishop"] |
            self.piece_bitboards["white_knight"] |
            self.piece_bitboards["white_pawn"]
        )

        self.black_occupancy = (
            self.piece_bitboards["black_king"] |
            self.piece_bitboards["black_queen"] |
            self.piece_bitboards["black_rook"] |
            self.piece_bitboards["black_bishop"] |
            self.piece_bitboards["black_knight"] |
            self.piece_bitboards["black_pawn"]
        )

        self.all_occupancy = self.white_occupancy | self.black_occupancy

    # Set all pieces in starting position.
    # Suggested order:
    # 1. clear position
    # 2. place pieces
    # 3. reset side-to-move / castling / clocks
    # 4. refresh occupancy
    def reset(self) -> None:
        self.piece_bitboards = self._init_piece_bitboards()

        self.side_to_move = "white"
        self.castling_rights = {
            "white_kingside": True,
            "white_queenside": True,
            "black_kingside": True,
            "black_queenside": True,
        }

        self.en_passant_square = None
        self.halfmove_clock = 0
        self.fullmove_number = 1
        self.history = []

        self._refresh_occupancy()

    @staticmethod
    def _validate_square(square: int) -> None:
        if type(square) is not int:
            raise TypeError("square must be an integer")

        if not 0 <= square < 64:
            raise ValueError(
                f"square must be between 0 and 63, got {square}"
            )

    # Returns piece at square (index)
    def piece_at(self, square: int) -> str | None:
        self._validate_square(square)

        # Convert it into 64-bit number
        mask = 1 << square

        # Loop over all the bitboards and find if a piece is present
        # Bitwise AND operator checks if bit matches, then a piece is there
        for piece, bitboard in self.piece_bitboards.items():
            if mask & bitboard:
                return piece

        return None

    # Returns color of piece at location
    def color_at(self, square: int) -> str | None:
        self._validate_square(square)

        mask = 1 << square

        if mask & self.white_occupancy:
            return "white"

        if mask & self.black_occupancy:
            return "black"

        return None 

    def is_empty(self, square: int) -> bool:
        self._validate_square(square)

        mask = 1 << square

        return not (mask & self.white_occupancy) and not (mask & self.black_occupancy)

    # Needed before check detection.
    def king_square(self, side: str) -> int:
        # TODO: Validate the input with error handling

        king_bitboard = self.piece_bitboards["f{side}_king"]

        # The king's location
        return king_bitboard.bit_length() - 1

    # Attack detection should come before legal move generation.
    # Good internal order:
    # - pawn attacks
    # - knight attacks
    # - king attacks
    # - bishop/queen diagonals
    # - rook/queen files/ranks
    def is_square_attacked(self, square, by_side):
        pass

    def in_check(self, side):
        pass

    # Make/undo is the backbone of both legality checks and future search.
    # Suggested order inside make_move:
    # 1. save reversible state
    # 2. identify moving piece
    # 3. handle capture
    # 4. move piece
    # 5. update special state
    # 6. switch turn
    # 7. refresh occupancy
    def make_move(self, move):
        pass

    def undo_move(self):
        pass

    # These helpers keep make/undo easier to reason about.
    def _push_state(self):
        pass

    def _pop_state(self):
        pass

    def _move_piece(self, piece, from_sq, to_sq):
        pass

    def _remove_piece(self, piece, square):
        pass

    def _place_piece(self, piece, square):
        pass

    # Only build this after make/undo/check works.
    # Clean pipeline:
    # generate pseudo-legal -> make -> reject if still in check -> undo
    def generate_legal_moves(self):
        pass
