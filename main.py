from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class RappelApp(App):

    def build(self):
        layout = BoxLayout( orientation="vertical", padding=20, spacing=12  )
        self.numero = TextInput(
            hint_text="Numéro de téléphone",
            multiline=False,
            size_hint_y = 0.01
        )
        self.bouton = Button(text = "Envoyer", size_hint_y = 0.0007)
        
        layout.add_widget(self.numero)
        layout.add_widget(self.bouton)
        return layout

if __name__ == "__main__":
     RappelApp().run()
