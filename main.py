from kivy.utils import platform
from kivy.config import Config

if platform not in ("android", "ios"):
    Config.set("graphics", "width", "360")
    Config.set("graphics", "height", "740")
    Config.set("graphics", "resizable", False)
    
from kivy.animation import Animation
from kivy.graphics import Color, Ellipse, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget

from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFlatButton, MDIconButton
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import MDDialog
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.list import MDList, OneLineListItem


class BotonCircularRosa(AnchorLayout):
    """Botón perfectamente circular con sombra rosita pastel."""

    def __init__(self, texto, color_fondo, color_texto, color_sombra, al_presionar, **kwargs):
        super().__init__(**kwargs)
        self.anchor_x = "center"
        self.anchor_y = "center"

        self.tarjeta = MDCard(
            size_hint=(None, None),
            size=(dp(66), dp(66)),
            radius=[dp(33)],
            md_bg_color=color_fondo,
            shadow_color=color_sombra,
            shadow_softness=8,
            shadow_offset=(0, -3),
            elevation=2,
            ripple_behavior=True,
        )
        self.tarjeta.text = texto
        self.tarjeta.bind(on_release=lambda x: self._clic(al_presionar))

        self.lbl = MDLabel(
            text=texto,
            halign="center",
            valign="center",
            font_size="17sp" if texto == "DEL" else "21sp",
            bold=True,
            theme_text_color="Custom",
            text_color=color_texto,
        )
        self.tarjeta.add_widget(self.lbl)
        self.add_widget(self.tarjeta)
        self.bind(size=self._ajustar_circulo)

    def _ajustar_circulo(self, *args):
        lado = min(self.width, self.height)
        if lado > 0:
            self.tarjeta.size = (lado, lado)
            self.tarjeta.radius = [lado / 2.0]

    def _clic(self, al_presionar):
        if not self.disabled and al_presionar:
            al_presionar(self.tarjeta)


class SwitchRosaONOFF(ButtonBehavior, FloatLayout):
    """Interruptor tipo cápsula deslizante con el rosa pastel de los números."""

    def __init__(self, al_cambiar=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (dp(86), dp(36))
        self.encendido = True
        self.al_cambiar = al_cambiar

        with self.canvas.before:
            Color(1, 1, 1, 0.9)
            self.borde_ext = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(18)])
            self.color_fondo = Color(0.984, 0.812, 0.878, 1)
            self.fondo_int = RoundedRectangle(
                pos=(self.x + dp(2.5), self.y + dp(2.5)),
                size=(self.width - dp(5), self.height - dp(5)),
                radius=[dp(15.5)],
            )

        self.lbl_estado = MDLabel(
            text="ON",
            bold=True,
            theme_text_color="Custom",
            text_color=(0.337, 0.0, 0.153, 1),  
            font_style="Subtitle2",
            halign="left",
            valign="center",
            size_hint=(None, None),
            size=(dp(40), dp(31)),
            pos=(self.x + dp(12), self.y + dp(2.5)),
        )
        self.add_widget(self.lbl_estado)

        self.circulo = Widget(
            size_hint=(None, None),
            size=(dp(28), dp(28)),
            pos=(self.right - dp(32), self.y + dp(4)),
        )
        with self.circulo.canvas:
            Color(0.65, 0.65, 0.68, 0.45)
            self.sombra_circulo = Ellipse(
                pos=(self.circulo.x, self.circulo.y - dp(1)), size=self.circulo.size
            )
            Color(1, 1, 1, 1)
            self.forma_circulo = Ellipse(pos=self.circulo.pos, size=self.circulo.size)

        self.circulo.bind(pos=self._actualizar_circulo)
        self.add_widget(self.circulo)
        self.bind(pos=self._actualizar_geometria, size=self._actualizar_geometria)

    def _actualizar_circulo(self, instance, value):
        self.forma_circulo.pos = value
        self.sombra_circulo.pos = (value[0], value[1] - dp(1))

    def _actualizar_geometria(self, *args):
        self.borde_ext.pos = self.pos
        self.borde_ext.size = self.size
        self.fondo_int.pos = (self.x + dp(2.5), self.y + dp(2.5))
        self.fondo_int.size = (self.width - dp(5), self.height - dp(5))

        if self.encendido:
            self.circulo.pos = (self.right - dp(32), self.y + dp(4))
            self.lbl_estado.pos = (self.x + dp(12), self.y + dp(2.5))
        else:
            self.circulo.pos = (self.x + dp(4), self.y + dp(4))
            self.lbl_estado.pos = (self.x + dp(34), self.y + dp(2.5))

    def on_release(self):
        self.encendido = not self.encendido

        if self.encendido:
            self.color_fondo.rgba = (0.984, 0.812, 0.878, 1) 
            self.lbl_estado.text = "ON"
            self.lbl_estado.text_color = (0.337, 0.0, 0.153, 1) 
            self.lbl_estado.halign = "left"
            Animation(pos=(self.right - dp(32), self.y + dp(4)), duration=0.18).start(self.circulo)
            Animation(pos=(self.x + dp(12), self.y + dp(2.5)), duration=0.18).start(self.lbl_estado)
        else:
            self.color_fondo.rgba = (0.988, 0.894, 0.925, 1)  
            self.lbl_estado.text = "OFF"
            self.lbl_estado.text_color = (0.678, 0.078, 0.341, 1)  
            self.lbl_estado.halign = "right"
            Animation(pos=(self.x + dp(4), self.y + dp(4)), duration=0.18).start(self.circulo)
            Animation(pos=(self.x + dp(34), self.y + dp(2.5)), duration=0.18).start(self.lbl_estado)

        if self.al_cambiar:
            self.al_cambiar(self.encendido)


class CalculadoraApp(MDApp):
    def build(self):
        self.title = "DOME CALCULATOR"
        self.theme_cls.primary_palette = "Pink"
        self.theme_cls.theme_style = "Light"

        self.encendida = True
        self.expresion = ""
        self.historial = []
        self.botones_calc = []
        self.dialogo_historial = None

        root = MDBoxLayout(
            orientation="vertical",
            md_bg_color="#FDF2F6",
            padding=[dp(12), dp(12), dp(12), dp(14)],
            spacing=dp(12),
        )

        barra_redonda = MDCard(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(60),
            radius=[dp(22)],
            md_bg_color="#F4689B",
            shadow_color="#F06292",
            shadow_softness=10,
            elevation=2,
            padding=[dp(8), dp(6), dp(12), dp(6)],
            spacing=dp(4),
        )

        btn_historial = MDIconButton(
            icon="history",
            theme_text_color="Custom",
            text_color="#FFFFFF",
            icon_size=dp(26),
            pos_hint={"center_y": 0.5},
            on_release=self.abrir_historial,
        )

        lbl_titulo = MDLabel(
            text="DOME CALCULATOR",
            bold=True,
            theme_text_color="Custom",
            text_color="#FFFFFF",
            font_style="Subtitle2",
            halign="center",
            valign="center",
        )

        self.btn_on_off = SwitchRosaONOFF(al_cambiar=self.alternar_encendido)
        self.btn_on_off.pos_hint = {"center_y": 0.5}

        barra_redonda.add_widget(btn_historial)
        barra_redonda.add_widget(lbl_titulo)
        barra_redonda.add_widget(self.btn_on_off)
        root.add_widget(barra_redonda)

        pantalla_box = MDCard(
            orientation="vertical",
            size_hint_y=0.28,
            padding=[dp(20), dp(16), dp(20), dp(14)],
            md_bg_color="#FCE4EC",
            radius=[dp(22)],
            shadow_color="#F48FB1",
            shadow_softness=12,
            elevation=3,
        )

        self.lbl_operacion = MDLabel(
            text="",
            halign="right",
            valign="top",
            font_style="Subtitle1",
            theme_text_color="Custom",
            text_color="#AD1457",
            size_hint_y=0.40,
        )

        self.lbl_pantalla = MDLabel(
            text="0",
            halign="right",
            valign="bottom",
            bold=True,
            font_style="H3",
            theme_text_color="Custom",
            text_color="#560027",
            size_hint_y=0.60,
        )
        pantalla_box.add_widget(self.lbl_operacion)
        pantalla_box.add_widget(self.lbl_pantalla)
        root.add_widget(pantalla_box)

        teclado = MDGridLayout(cols=4, spacing=dp(9), size_hint_y=0.72)

        botones = [
            "C",  "DEL", "%", "/",
            "7",  "8",   "9", "*",
            "4",  "5",   "6", "-",
            "1",  "2",   "3", "+",
            "00", "0",   ".", "=",
        ]

        for texto in botones:
            if texto in ["C", "DEL", "%", "/", "*", "-", "+"]:
                color_fondo = "#F4689B"
                color_texto = "#FFFFFF"
                color_sombra = "#F06292"
            elif texto == "=":
                color_fondo = "#E91E63"
                color_texto = "#FFFFFF"
                color_sombra = "#EC407A"
            else:
                color_fondo = "#FBCFE0"
                color_texto = "#560027"
                color_sombra = "#F48FB1"

            btn = BotonCircularRosa(
                texto=texto,
                color_fondo=color_fondo,
                color_texto=color_texto,
                color_sombra=color_sombra,
                al_presionar=self.presionar_boton,
            )
            self.botones_calc.append(btn)
            teclado.add_widget(btn)

        root.add_widget(teclado)
        return root

    def alternar_encendido(self, estado):
        self.encendida = estado

        if self.encendida:
            self.expresion = ""
            self.lbl_operacion.text = ""
            self.lbl_pantalla.text = "0"
            for btn in self.botones_calc:
                btn.disabled = False
                btn.opacity = 1.0
        else:
            self.expresion = ""
            self.lbl_operacion.text = ""
            self.lbl_pantalla.text = "---"
            for btn in self.botones_calc:
                btn.disabled = True
                btn.opacity = 0.55

    def presionar_boton(self, instance):
        if not self.encendida:
            return

        valor = instance.text

        if valor == "C":
            self.expresion = ""
            self.lbl_operacion.text = ""
            self.lbl_pantalla.text = "0"

        elif valor == "DEL":
            self.expresion = self.expresion[:-1]
            self.lbl_pantalla.text = self.expresion if self.expresion else "0"

        elif valor == "%":
            if not self.expresion:
                return
            try:
                resultado_pct = float(eval(self.expresion)) / 100
                texto_res = self._formatear_numero(resultado_pct)
                self.expresion = texto_res
                self.lbl_pantalla.text = texto_res
            except Exception:
                self.lbl_pantalla.text = "Error"
                self.expresion = ""

        elif valor == "=":
            if not self.expresion:
                return
            try:
                operacion_actual = self.expresion
                resultado = self._formatear_numero(eval(operacion_actual))
                operacion_completa = f"{operacion_actual} = {resultado}"
                self.historial.insert(0, operacion_completa)
                self.lbl_operacion.text = f"{operacion_actual} ="
                self.lbl_pantalla.text = resultado
                self.expresion = resultado
            except ZeroDivisionError:
                self.lbl_operacion.text = f"{self.expresion} ="
                self.lbl_pantalla.text = "Error: Div / 0"
                self.expresion = ""
            except Exception:
                self.lbl_pantalla.text = "Error"
                self.expresion = ""

        else:
            if valor in ["+", "-", "*", "/"] and (
                not self.expresion or self.expresion[-1] in ["+", "-", "*", "/"]
            ):
                return
            if self.lbl_pantalla.text in ("0", "Error", "Error: Div / 0") and valor not in (".", "+", "-", "*", "/"):
                self.expresion = ""
            self.expresion += valor
            self.lbl_pantalla.text = self.expresion if self.expresion else "0"

    def _formatear_numero(self, num):
        if isinstance(num, float) and num.is_integer():
            return str(int(num))
        return str(round(num, 8))

    def abrir_historial(self, instance):
        scroll = ScrollView(size_hint_y=None, height=dp(260))
        lista = MDList()

        if not self.historial:
            lista.add_widget(
                OneLineListItem(
                    text="No hay operaciones todavía.",
                    theme_text_color="Custom",
                    text_color="#880E4F",
                )
            )
        else:
            for item in self.historial:
                lista.add_widget(
                    OneLineListItem(
                        text=item,
                        theme_text_color="Custom",
                        text_color="#880E4F",
                        on_release=lambda x, registro=item: self.usar_desde_historial(registro),
                    )
                )

        scroll.add_widget(lista)

        self.dialogo_historial = MDDialog(
            title="Historial de operaciones",
            type="custom",
            content_cls=scroll,
            buttons=[
                MDFlatButton(
                    text="LIMPIAR",
                    theme_text_color="Custom",
                    text_color="#E91E63",
                    on_release=self.limpiar_historial,
                ),
                MDFlatButton(
                    text="CERRAR",
                    theme_text_color="Custom",
                    text_color="#880E4F",
                    on_release=lambda x: self.dialogo_historial.dismiss(),
                ),
            ],
        )
        self.dialogo_historial.open()

    def usar_desde_historial(self, registro):
        if self.encendida and "=" in registro:
            resultado = registro.split("=")[-1].strip()
            self.expresion = resultado
            self.lbl_operacion.text = registro
            self.lbl_pantalla.text = resultado
        if self.dialogo_historial:
            self.dialogo_historial.dismiss()

    def limpiar_historial(self, instance):
        self.historial.clear()
        if self.dialogo_historial:
            self.dialogo_historial.dismiss()


if __name__ == "__main__":
    CalculadoraApp().run()
