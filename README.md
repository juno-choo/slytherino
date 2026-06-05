# Python Chess Engine

A portfolio-focused chess engine written from scratch in Python.

The goal of this project is to learn chess engine architecture, bitboard-based board representations, move generation, and game tree search while building an engine capable of reaching approximately club-player strength.

## Features

### Current Goals

* Bitboard-based board representation
* Legal move generation
* Minimax search
* Alpha-Beta pruning
* Position evaluation
* CLI-based interaction
* UCI move input (`e2e4`, `g1f3`, etc.)
* Perft testing
* Clean and maintainable architecture

### Non-Goals

The following are intentionally out of scope for v1:

* GUI
* Web interface
* Multiplayer
* Neural networks
* Reinforcement learning
* Opening books
* Endgame tablebases
* Online play
* Third-party chess libraries

---

## User Experience

The engine acts as an analysis assistant.

After every move entered by the user, the engine calculates and suggests the best move for the side to move.

The user may follow the recommendation or play any legal move instead.

### Example Session

```text
You are White.

Suggested Move:
e2e4 (+0.32)

White:
e2e4

Suggested Move:
c7c5 (-0.28)

Black:
c7c5

Suggested Move:
g1f3 (+0.35)

White:
```

The engine continuously adapts to the current board state regardless of whether the user follows its recommendations.

---

## Project Goals

### Learning Goals

* Bitboards
* Chess move generation
* Search algorithms
* Minimax
* Alpha-Beta pruning
* Zobrist hashing
* Transposition tables
* Engine architecture
* Performance optimization

### Success Criteria

The project is considered successful when:

* Users can enter legal chess moves in UCI notation
* The engine maintains a valid board state
* The engine returns a best move within approximately 5 seconds
* The engine recalculates after any user move
* The engine defeats casual players consistently
* The codebase is clean enough for portfolio presentation and technical interviews

---

## Architecture

```text
chess_engine/
│
├── main.py
│
├── engine/
│   ├── board.py
│   ├── move.py
│   ├── bitboard.py
│   ├── move_generator.py
│   ├── evaluator.py
│   ├── search.py
│   ├── perft.py
│   └── constants.py
│
└── tests/
```

---

## Core Components

### Board

Responsible for:

* Current game state
* Making moves
* Undoing moves
* Check detection
* Checkmate detection

Stores:

* Piece bitboards
* Side to move
* Castling rights
* En passant square
* Halfmove clock
* Fullmove number

---

### Move

Represents a chess move.

Contains:

* Source square
* Destination square
* Promotion information
* Capture information
* Castling information

Contains no engine logic.

---

### Move Generator

Responsible for generating legal moves.

Includes:

* Pawn moves
* Knight moves
* Bishop moves
* Rook moves
* Queen moves
* King moves
* Castling
* En passant
* Promotions

---

### Evaluator

Scores a chess position.

Initial evaluation:

```text
Material
+
Piece-Square Tables
```

Initial piece values:

```text
Pawn   = 100
Knight = 320
Bishop = 330
Rook   = 500
Queen  = 900
King   = Infinite
```

Future evaluation improvements:

* Mobility
* King safety
* Passed pawns
* Pawn structure
* Piece activity

---

### Search

Responsible for selecting the best move.

Algorithms:

* Minimax
* Alpha-Beta Pruning
* Move Ordering
* Iterative Deepening

Example API:

```python
best_move = search.find_best_move(board)
```

---

## Board Representation

The engine uses bitboards internally.

Each piece type has its own 64-bit board.

Example:

```text
White Pawns
White Knights
White Bishops
White Rooks
White Queens
White King

Black Pawns
Black Knights
Black Bishops
Black Rooks
Black Queens
Black King
```

This provides efficient move generation and evaluation.

---

## Move Input

Moves are entered using UCI notation.

Examples:

```text
e2e4
g1f3
e7e8q
```

Standard algebraic notation is not supported in v1.

Examples of unsupported notation:

```text
Nf3
Qxe5+
O-O
```

---

## Development Roadmap

### Milestone 1 — Board Foundation

Deliverables:

* Board class
* Move class
* Bitboards
* Board printing

---

### Milestone 2 — Move Generation

Implement pseudo-legal move generation for:

* Pawns
* Knights
* Bishops
* Rooks
* Queens
* Kings

---

### Milestone 3 — Legal Move Generation

Implement:

* Check detection
* Pins
* Castling
* En passant
* Promotions

Engine now understands legal chess.

---

### Milestone 4 — Perft

Implement:

```python
perft(depth)
```

Validate against known results:

```text
Depth 1 = 20
Depth 2 = 400
Depth 3 = 8902
Depth 4 = 197281
```

Search development should not begin until Perft passes.

---

### Milestone 5 — Basic Engine

Implement:

* Material evaluation
* Minimax
* Alpha-Beta pruning

Target search depth:

```text
3–4 plies
```

Engine becomes playable.

---

### Milestone 6 — Strength Improvements

Implement:

* Move Ordering
* Iterative Deepening
* Zobrist Hashing
* Transposition Tables
* Quiescence Search

Target strength:

```text
~1800 Elo
```

---

## Testing

### Unit Tests

Verify:

* Move generation
* Castling
* En passant
* Promotions
* Check detection

### Perft Tests

Perft serves as the primary correctness validation for move generation.

Known positions must produce known node counts.

---

## Future Enhancements

Potential future work after v1:

* Opening books
* Endgame tablebases
* UCI protocol support
* PGN import/export
* GUI frontend
* Web application
* Engine vs engine play
* Tournament support

---

## License

MIT License

