import flet as ft
from modelo.estado import EstadoSistema


def construir_vista_historial(estado: EstadoSistema, on_refrescar_todo):
    lista_eventos = ft.ListView(expand=True, spacing=8, auto_scroll=False)

    def agregar_evento(titulo: str, detalle: str, tipo: str = "INFO"):
        hora = estado.obtener_hora_actual()
        if tipo == "GAS":
            color_borde = ft.Colors.RED_400
            icono = ft.Icons.LOCAL_FIRE_DEPARTMENT_ROUNDED
        elif tipo == "INTRUSION":
            color_borde = ft.Colors.AMBER_400
            icono = ft.Icons.SECURITY_ROUNDED
        else:
            color_borde = ft.Colors.CYAN_400
            icono = ft.Icons.INFO_OUTLINE_ROUNDED

        item = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(icono, color=color_borde, size=22),
                    ft.Column(
                        [
                            ft.Text(f"[{hora}] {titulo}", weight=ft.FontWeight.BOLD, size=13),
                            ft.Text(detalle, size=12, color=ft.Colors.WHITE70),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                ]
            ),
            bgcolor=ft.Colors.BLUE_GREY_800,
            border=ft.border.only(left=ft.BorderSide(4, color_borde)),
            padding=10,
            border_radius=6,
        )
        lista_eventos.controls.insert(0, item)
        if len(lista_eventos.controls) > 40:
            lista_eventos.controls.pop()

    def limpiar_lista(e):
        lista_eventos.controls.clear()
        agregar_evento("Historial Limpiado", "El operador vació la lista de eventos anteriores.")
        on_refrescar_todo()

    card_historial = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Row([ft.Icon(ft.Icons.HISTORY_ROUNDED, color=ft.Colors.PURPLE_300), ft.Text("Bitácora de Eventos del Barrio", size=17, weight=ft.FontWeight.BOLD)]),
                        ft.ElevatedButton("Limpiar Lista", icon=ft.Icons.DELETE_SWEEP, on_click=limpiar_lista),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(
                    "Los eventos más recientes aparecen arriba. Rojo indica alerta de humo/gas, naranja indica intrusión y azul son cambios normales.",
                    size=12,
                    color=ft.Colors.WHITE70,
                ),
                ft.Divider(height=8, color=ft.Colors.WHITE12),
                ft.Container(content=lista_eventos, height=280),
            ],
            spacing=8,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=18,
        border_radius=12,
    )

    card_guia_rapida = ft.Container(
        content=ft.Column(
            [
                ft.Row([ft.Icon(ft.Icons.HELP_OUTLINE_ROUNDED, color=ft.Colors.BLUE_300), ft.Text("¿Cómo funciona este sistema?", size=16, weight=ft.FontWeight.BOLD)]),
                ft.Text("• Alarma Roja (Humo / Gas): Se activa cuando el aire supera el límite configurado o al pulsar el botón rojo.", size=12, color=ft.Colors.WHITE70),
                ft.Text("• Alarma Naranja (Intrusión): Se activa al detectar movimiento sospechoso en el perímetro o al pulsar el botón naranja.", size=12, color=ft.Colors.WHITE70),
                ft.Text("• Conexión IoT (ESP32 + MQTT): Envía alertas en tiempo real al poste comunitario usando el servidor broker.hivemq.com.", size=12, color=ft.Colors.WHITE70),
            ],
            spacing=6,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=16,
        border_radius=12,
    )

    vista = ft.Column(
        [
            ft.Text("Historial y Guía del Sistema", size=19, weight=ft.FontWeight.BOLD),
            card_historial,
            card_guia_rapida,
        ],
        spacing=12,
    )
    return vista, agregar_evento