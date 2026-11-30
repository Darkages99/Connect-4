# Connect 4

Two-player Connect 4 in the terminal, written in plain Python with no
libraries.

## Run it

```bash
python V2.1.py
```

Players take turns typing a column number from **1** to **7**. Player one is
`X` and player two is `O`. The first to line up four in a row (across, down or
diagonally) wins. A full board is a draw.

## How it works

- **The board is a 6 × 7 2D list** of `" "`, `"X"` and `"O"`, indexed `[row][column]`.
- **Gravity:** `Board.free(col)` scans a column from the bottom row up and
  returns the first empty row, or `-1` if the column is full. Full or
  out-of-range columns are rejected, and the player is asked again.
- **Win check after every move:** `Connect.Four` looks along the column, the
  row and both diagonals through the piece just played, counting runs of the
  same symbol.
- **Draw:** `Board.draw()` returns true once there are no empty cells left.

## Versions

`V2.1.py` is the current version. The change from 2.0 is that players now
choose columns 1–7 instead of 0–6.
