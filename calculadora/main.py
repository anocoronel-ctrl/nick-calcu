from kivy.metrics import dp
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFillRoundFlatButton, MDRaisedButton, MDFlatButton
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView


class CalculatorApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.expression = ""
        self.history = []

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Teal"

        root = MDBoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))

        # Historial scrollable
        self.history_label = MDLabel(
            text="Historial vacío",
            halign="right",
            size_hint_y=None,
            theme_text_color="Secondary",
        )
        self.history_label.bind(texture_size=self._update_history_height)

        scroll = MDScrollView(size_hint_y=0.28)
        scroll.add_widget(self.history_label)
        root.add_widget(scroll)

        # Pantalla principal
        self.display = MDLabel(
            text="0",
            halign="right",
            font_style="H3",
            size_hint_y=0.14,
        )
        root.add_widget(self.display)

        # Teclado
        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["CLR_H", "0", ".", "="],
        ]

        grid = MDGridLayout(cols=4, spacing=dp(8), size_hint_y=0.58)
        for row in buttons:
            for key in row:
                label = "Hist×" if key == "CLR_H" else key
                if key in ("C", "⌫", "CLR_H"):
                    btn = MDFlatButton(
                        text=label,
                        size_hint=(1, 1),
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                elif key in ("=", "/", "*", "-", "+", "%"):
                    btn = MDFillRoundFlatButton(
                        text=label,
                        size_hint=(1, 1),
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                else:
                    btn = MDRaisedButton(
                        text=label,
                        size_hint=(1, 1),
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def _update_history_height(self, instance, value):
        instance.height = max(value[1], dp(40))

    def on_key(self, key: str):
        if key == "C":
            self.expression = ""
            self.display.text = "0"
        elif key == "⌫":
            self.expression = self.expression[:-1]
            self.display.text = self.expression or "0"
        elif key == "CLR_H":
            self.history.clear()
            self.history_label.text = "Historial vacío"
        elif key == "=":
            self._evaluate()
        else:
            if self.display.text == "Error":
                self.expression = ""
            self.expression += key
            self.display.text = self.expression

    def _evaluate(self):
        if not self.expression:
            return
        expr = self.expression.replace("%", "/100")
        try:
            result = eval(expr, {"__builtins__": None}, {})
            if isinstance(result, float):
                result = round(result, 8)
            result_str = str(result)
            self.history.append(f"{self.expression} = {result_str}")
            self.history_label.text = "\n".join(self.history[-20:])
            self.display.text = result_str
            self.expression = result_str
        except Exception:
            self.display.text = "Error"
            self.expression = ""


if __name__ == "__main__":
    CalculatorApp().run()