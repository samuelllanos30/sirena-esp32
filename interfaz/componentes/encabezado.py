import os
import flet as ft
from modelo.estado import EstadoSistema


def construir_encabezado(estado: EstadoSistema, on_cambiar_sector):
    # Busca logo.png o logo.jpg dentro de assets/
    ruta_logo = None
    for nombre in ("assets/logo.png", "assets/logo.jpg"):
        if os.path.exists(nombre):
            ruta_logo = nombre
            break

    widget_logo = (
        ft.Image(src=ruta_logo, width=54, height=54, border_radius=12, fit=ft.ImageFit.COVER)
        if ruta_logo
        else ft.Container(
            content=ft.Icon(ft.Icons.CAMPAIGN_ROUNDED, color=ft.Colors.CYAN_300, size=32),
            bgcolor=ft.Colors.BLUE_GREY_800,
            padding=10,
            border_radius=12,
        )
    )

    dropdown_sector = ft.Dropdown(
        label="Barrio o Sector Vigilado",
        value=estado.sector,
        options=[
            ft.dropdown.Option("Sector Centro - Parque Principal"),
            ft.dropdown.Option("Sector Norte - Salón Comunal"),
            ft.dropdown.Option("Sector Sur - Zona Industrial"),
        ],
        width=310,
        on_change=on_cambiar_sector,
    )

    barra_superior = ft.Row(
        [
            ft.Row(
                [
                    widget_logo,
                    ft.Column(
                        [
                            ft.Text("Alerta Vecinal Inteligente", size=22, weight=ft.FontWeight.BOLD),
                            ft.Text(
                                "Panel fácil de vigilancia comunitaria contra incendios e intrusiones",
                                size=13,
                                color=ft.Colors.WHITE70,
                            ),
                        ],
                        spacing=2,
                    ),
                ],
                spacing=14,
            ),
            dropdown_sector,
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        wrap=True,
    )

    # Banner dinámico de estado general
    icono_banner = ft.Icon(ft.Icons.VERIFIED_USER_ROUNDED, color=ft.Colors.GREEN_300, size=34)
    titulo_banner = ft.Text(
        "BARRIO SEGURO • VIGILANCIA ACTIVA",
        size=17,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.GREEN_200,
    )
    subtitulo_banner = ft.Text(
        "No se detecta humo ni movimientos sospechosos en este momento.",
        size=13,
        color=ft.Colors.WHITE70,
    )
    etiqueta_tipo = ft.Container(
        content=ft.Text("SIN NOVEDADES", size=11, weight=ft.FontWeight.BOLD),
        bgcolor=ft.Colors.GREEN_800,
        padding=ft.padding.symmetric(horizontal=12, vertical=6),
        border_radius=20,
    )

    banner = ft.Container(
        content=ft.Row(
            [
                icono_banner,
                ft.Column([titulo_banner, subtitulo_banner], spacing=2, expand=True),
                etiqueta_tipo,
            ]
        ),
        bgcolor=ft.Colors.GREEN_900,
        border=ft.border.all(2, ft.Colors.GREEN_500),
        border_radius=12,
        padding=14,
    )

    def actualizar_banner():
        if not estado.sirena_activa:
            banner.bgcolor = ft.Colors.GREEN_900
            banner.border = ft.border.all(2, ft.Colors.GREEN_500)
            icono_banner.name = ft.Icons.VERIFIED_USER_ROUNDED
            icono_banner.color = ft.Colors.GREEN_300
            titulo_banner.value = "BARRIO SEGURO • VIGILANCIA ACTIVA"
            titulo_banner.color = ft.Colors.GREEN_200
            subtitulo_banner.value = f"Vigilando {estado.sector} • Todo funciona con normalidad"
            etiqueta_tipo.content.value = "TODO EN CALMA"
            etiqueta_tipo.bgcolor = ft.Colors.GREEN_800
        elif estado.tipo_alarma == "GAS":
            banner.bgcolor = ft.Colors.RED_900
            banner.border = ft.border.all(2, ft.Colors.RED_400)
            icono_banner.name = ft.Icons.LOCAL_FIRE_DEPARTMENT_ROUNDED
            icono_banner.color = ft.Colors.RED_200
            titulo_banner.value = "¡EMERGENCIA POR HUMO O FUGA DE GAS!"
            titulo_banner.color = ft.Colors.WHITE
            subtitulo_banner.value = f"{estado.motivo_alarma} • {estado.sector}"
            etiqueta_tipo.content.value = "ALERTA DE INCENDIO / GAS"
            etiqueta_tipo.bgcolor = ft.Colors.RED_600
        else:  # INTRUSION
            banner.bgcolor = ft.Colors.DEEP_ORANGE_900
            banner.border = ft.border.all(2, ft.Colors.AMBER_400)
            icono_banner.name = ft.Icons.SECURITY_ROUNDED
            icono_banner.color = ft.Colors.AMBER_200
            titulo_banner.value = "¡ALERTA DE SEGURIDAD POR INTRUSIÓN!"
            titulo_banner.color = ft.Colors.WHITE
            subtitulo_banner.value = f"{estado.motivo_alarma} • {estado.sector}"
            etiqueta_tipo.content.value = "ALERTA DE INTRUSIÓN"
            etiqueta_tipo.bgcolor = ft.Colors.AMBER_700

    contenedor_completo = ft.Column([barra_superior, banner], spacing=12)
    return contenedor_completo, actualizar_banner