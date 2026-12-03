from typing import Callable, Tuple
import flet as ft
from modelo.estado import EstadoSistema


def _crear_badge(texto_inicial: str) -> ft.Container:
    """Crea una insignia visual estándar para el estado de los actuadores."""
    return ft.Container(
        content=ft.Text(texto_inicial, weight=ft.FontWeight.BOLD, size=12),
        bgcolor=ft.Colors.BLUE_GREY_700,
        padding=ft.padding.symmetric(horizontal=14, vertical=6),
        border_radius=20,
    )


def construir_vista_actuadores(
    estado: EstadoSistema,
    on_activar_alarma: Callable[[str, str], None],
    on_silenciar: Callable,
) -> Tuple[ft.Column, Callable[[], None]]:
    """Construye la vista de monitoreo físico y control manual de la sirena."""
    badge_sirena = _crear_badge("APAGADA")
    badge_tipo = _crear_badge("NINGUNA")
    badge_corriente = _crear_badge("EN ESPERA (SIN CORRIENTE)")
    txt_sonido = ft.Text("Silencio total (0 Hz)", size=14, color=ft.Colors.WHITE70)

    # 1. Creamos el botón en una variable ANTES de actualizar_actuadores()
    btn_silenciar = ft.ElevatedButton(
        "APAGAR Y SILENCIAR SIRENA",
        icon=ft.Icons.VOLUME_OFF_ROUNDED,
        bgcolor=ft.Colors.BLUE_GREY_700,
        color=ft.Colors.WHITE,
        height=46,
        width=float("inf"),
        tooltip="Detiene el sonido de la sirena y devuelve el sistema a estado seguro",
        on_click=on_silenciar,
    )

    def actualizar_actuadores():
        if estado.sirena_activa:
            badge_sirena.content.value = "SONANDO AHORA"
            badge_sirena.bgcolor = ft.Colors.RED_600 if estado.tipo_alarma == "GAS" else ft.Colors.AMBER_700

            if estado.tipo_alarma == "GAS":
                badge_tipo.content.value = "EMERGENCIA HUMO / GAS"
                badge_tipo.bgcolor = ft.Colors.RED_700
                txt_sonido.value = f"Tono continuo de evacuación ({estado.frecuencia_hz} Hz)"
            else:
                badge_tipo.content.value = "ALERTA DE INTRUSIÓN"
                badge_tipo.bgcolor = ft.Colors.DEEP_ORANGE_700
                txt_sonido.value = f"Tono intermitente de seguridad ({estado.frecuencia_hz} Hz)"

            badge_corriente.content.value = "ACTIVADO (SIRENA EXTERIOR ENCENDIDA)"
            badge_corriente.bgcolor = ft.Colors.GREEN_700
            # 2. Cuando suena la alarma, el botón de silenciar se resalta en verde
            btn_silenciar.bgcolor = ft.Colors.GREEN_700
        else:
            badge_sirena.content.value = "APAGADA"
            badge_sirena.bgcolor = ft.Colors.BLUE_GREY_700
            badge_tipo.content.value = "NINGUNA ACTIVA"
            badge_tipo.bgcolor = ft.Colors.BLUE_GREY_700
            badge_corriente.content.value = "EN ESPERA (SIN CORRIENTE)"
            badge_corriente.bgcolor = ft.Colors.BLUE_GREY_700
            txt_sonido.value = "Silencio total (0 Hz)"
            # 3. Cuando está en silencio, vuelve a gris
            btn_silenciar.bgcolor = ft.Colors.BLUE_GREY_700

    card_estado_fisico = ft.Container(
        content=ft.Column(
            [
                ft.Row([ft.Icon(ft.Icons.SPEAKER_PHONE_ROUNDED, color=ft.Colors.CYAN_300), ft.Text("Estado Actual de los Equipos", size=17, weight=ft.FontWeight.BOLD)]),
                ft.Text("Muestra en lenguaje sencillo qué están haciendo los equipos físicos instalados en el poste.", size=12, color=ft.Colors.WHITE70),
                ft.Divider(height=10, color=ft.Colors.WHITE12),
                ft.Row([ft.Text("Estado de la Sirena Comunitaria:", size=14), badge_sirena], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Tipo de Emergencia Activa:", size=14), badge_tipo], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Interruptor de Potencia (Relé):", size=14), badge_corriente], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Row([ft.Text("Tipo de Sonido Emitido:", size=14), txt_sonido], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ],
            spacing=12,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=20,
        border_radius=12,
    )

    card_botones_manuales = ft.Container(
        content=ft.Column(
            [
                ft.Row([ft.Icon(ft.Icons.TOUCH_APP_ROUNDED, color=ft.Colors.AMBER_300), ft.Text("Botones de Activación Manual", size=17, weight=ft.FontWeight.BOLD)]),
                ft.Text(
                    "Si un vecino o vigía observa una emergencia antes de que los sensores la detecten, puede activar la alarma correspondiente manualmente:",
                    size=12,
                    color=ft.Colors.WHITE70,
                ),
                ft.Divider(height=10, color=ft.Colors.WHITE12),
                ft.Row(
                    [
                        ft.ElevatedButton(
                            "ALERTA DE HUMO / INCENDIO",
                            icon=ft.Icons.LOCAL_FIRE_DEPARTMENT_ROUNDED,
                            bgcolor=ft.Colors.RED_700,
                            color=ft.Colors.WHITE,
                            height=48,
                            expand=True,
                            on_click=lambda _: on_activar_alarma("GAS", "Activación manual por incendio/humo"),
                        ),
                        ft.ElevatedButton(
                            "ALERTA DE INTRUSIÓN / ROBO",
                            icon=ft.Icons.SECURITY_ROUNDED,
                            bgcolor=ft.Colors.DEEP_ORANGE_700,
                            color=ft.Colors.WHITE,
                            height=48,
                            expand=True,
                            on_click=lambda _: on_activar_alarma("INTRUSION", "Activación manual por intrusión sospechosa"),
                        ),
                    ],
                    spacing=14,
                ),
                # 4. Aquí simplemente colocamos la variable btn_silenciar dentro de la tarjeta
                btn_silenciar,
            ],
            spacing=14,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=20,
        border_radius=12,
    )

    vista = ft.Column(
        [
            ft.Text("Control de Sirena y Actuadores", size=19, weight=ft.FontWeight.BOLD),
            ft.Text("Desde esta ventana puedes encender manualmente cualquiera de las dos alarmas o silenciar el sistema.", size=13, color=ft.Colors.WHITE70),
            card_estado_fisico,
            card_botones_manuales,
        ],
        spacing=14,
    )
    return vista, actualizar_actuadores