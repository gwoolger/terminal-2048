from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Footer, Header, Input, Static
from logic import *

class Terminal2048(App):
    CSS_PATH = "style.tcss"
    
    def compose(self) -> ComposeResult:
        yield Header(Terminal2048)
        with Vertical(id="gamebox"):
            with Horizontal(id="score-bar"):
                yield Static(f"Score: {score}", id="current-score")
                yield Static(f"High Score: {highscore}", id="high-score")
        yield Footer()