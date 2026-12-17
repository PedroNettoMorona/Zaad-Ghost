from textual.app import App, ComposeResult
from textual.widgets import Button, Static, ProgressBar, RichLog
from textual.containers import Horizontal, Vertical

class TelaPokemon(App):
    CSS = """
    Screen { layout: vertical; }

    #arena { height: 1fr; padding: 1 2; }

    #linha_inimigo { height: 1fr; align: right top; }
    #linha_heroi { height: 1fr; align: left bottom; }

    .box_personagem {
        width: 35;
        height: auto;
        border: round cyan;
        padding: 0 1;
    }

    #painel_inferior { height: 9; border: round white; }
    #log { width: 2fr; border-right: solid gray; }
    #acoes { width: 1fr; align: center middle; padding: 0 1; }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="arena"):
            with Horizontal(id="linha_inimigo"):
                with Vertical(classes="box_personagem"):
                    yield Static("Spinne")
                    yield ProgressBar(total=30, show_eta=False, id="hp_inimigo")

            with Horizontal(id="linha_heroi"):
                with Vertical(classes="box_personagem"):
                    yield Static("Guerreiro")
                    yield ProgressBar(total=120, show_eta=False, id="hp_heroi")

        with Horizontal(id="painel_inferior"):
            yield RichLog(id="log", highlight=True)
            with Vertical(id="acoes"):
                yield Button("Atacar", id="atacar", variant="error")
                yield Button("Defender", id="defender", variant="primary")
                yield Button("Curar", id="curar", variant="success")

    def on_mount(self) -> None:
        self.query_one("#hp_inimigo", ProgressBar).update(progress=30)
        self.query_one("#hp_heroi", ProgressBar).update(progress=120)
        self.query_one("#log", RichLog).write("Uma Aranha selvagem apareceu!")

if __name__ == "__main__":
    TelaPokemon().run()