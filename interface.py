from textual.app import App, ComposeResult
from textual.containers import Grid, Horizontal, Vertical
from textual.widgets import Footer, Header, Static
from logic import *

class Terminal2048(App):
    CSS_PATH = "style.tcss"
    BINDINGS = [("q", "quit", "Quit")]
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id="gamebox"):
            with Horizontal(id="score-bar"):
                yield Static(f"Score: {score()}", id="current-score")
                yield Static(f"High Score: {highscore()}", id="high-score")
            with Grid(id="board"):
                for r in range(4):
                    for c in range(4):
                        yield Static("", id=f"tile-{r}-{c}", classes="tile")
        yield Footer()

    def on_mount(self) -> None:
        self.update_board()

    def update_board(self) -> None:
        board = get_board()
        for r in range(4):
            for c in range(4):
                value = board[r][c]
                tile = self.query_one(f"#tile-{r}-{c}", Static)
                tile.update(str(value) if value != 0 else "")
                tile.set_classes("tile")
                if value != 0:
                    tile.add_class(f"tile-{value}")