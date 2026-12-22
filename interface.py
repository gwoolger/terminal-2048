from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Footer, Header, Input, Static
import logic

class Terminal2048(App):
    CSS_PATH = "style.tcss"
    
    def compose(self) -> ComposeResult:
        yield Header(Terminal2048)
        yield Static("[][][][]\n" 
        "[][][][]\n" 
        "[][][][]\n"
        "[][][][]"
        )
        yield Footer()