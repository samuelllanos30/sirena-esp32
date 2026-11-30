import asyncio
import random
import flet as ft

from modelo.estado import EstadoSistema
from componentes.encabezado import construir_encabezado
from vistas.vista_sensores import construir_vista_sensores
from vistas.vista_actuadores import construir_vista_actuadores
from vistas.vista_config import construir_vista_config
from vistas.vista_historial import construir_vista_historial


def main(page: ft.Page):
    page.title = "Alerta Vecinal Inteligente - Sirena Comunitaria"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 18
    page.window.width = 1220
    page.window.height = 840

    estado = EstadoSistema()

    def refrescar_todo():
        actualizar_banner()
        actualizar_sensores()
        actualizar_actuadores()
        page.update()

    def activar_alarma(tipo: str, motivo: str):
        # Si ya está sonando por el mismo tipo, no repetimos el registro
        if not estado.sirena_activa or estado.tipo_alarma != tipo:
            estado.sirena_activa = True
            estado.tipo_alarma = tipo
            estado.motivo_alarma = motivo
            titulo = "EMERGENCIA HUMO/GAS" if tipo == "GAS" else "ALERTA DE INTRUSIÓN"
            agregar_evento(titulo, f"{motivo} ({estado.sector})", tipo=tipo)
            refrescar_todo()

    def silenciar_alarma(e=None):
        if estado.sirena_activa:
            estado.sirena_activa = False
            estado.tipo_alarma = "NINGUNA"
            estado.motivo_alarma = "Todo en calma"
            agregar_evento("SIRENA SILENCIADA", "Un operador apagó la alarma desde el panel.")
            refrescar_todo()

    def cambiar_sector(e):
        estado.sector = e.control.value
        agregar_evento("Cambio de Barrio", f"Ahora vigilando: {estado.sector}")
        refrescar_todo()

    # Construcción modular de cada parte de la interfaz
    encabezado, actualizar_banner = construir_encabezado(estado, cambiar_sector)
    vista_historial, agregar_evento = construir_vista_historial(estado, refrescar_todo)
    vista_sensores, actualizar_sensores = construir_vista_sensores(estado, activar_alarma, agregar_evento, refrescar_todo)
    vista_actuadores, actualizar_actuadores = construir_vista_actuadores(estado, activar_alarma, silenciar_alarma)
    vista_config = construir_vista_config(estado, activar_alarma, agregar_evento, refrescar_todo)

    vistas = [vista_sensores, vista_actuadores, vista_config, vista_historial]
    contenedor_ventana = ft.Container(content=vistas[0], expand=True, padding=ft.padding.only(left=16))

    def cambiar_ventana(e):
        contenedor_ventana.content = vistas[e.control.selected_index]
        page.update()

    menu_lateral = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=110,
        min_extended_width=180,
        bgcolor=ft.Colors.BLUE_GREY_900,
        destinations=[
            ft.NavigationRailDestination(icon=ft.Icons.SHOW_CHART_ROUNDED, label="Sensores\ny Gráficas"),
            ft.NavigationRailDestination(icon=ft.Icons.CAMPAIGN_ROUNDED, label="Sirena y\nActuadores"),
            ft.NavigationRailDestination(icon=ft.Icons.TUNE_ROUNDED, label="Ajustes y\nLímites"),
            ft.NavigationRailDestination(icon=ft.Icons.HISTORY_ROUNDED, label="Historial\ny Guía"),
        ],
        on_change=cambiar_ventana,
    )

    async def ciclo_telemetria():
        while True:
            await asyncio.sleep(2.0)
            if estado.auto_gas:
                estado.nivel_gas = max(200, min(2200, estado.nivel_gas + random.randint(-120, 140)))
            if estado.auto_intrusion:
                estado.nivel_intrusion = max(5, min(55, estado.nivel_intrusion + random.randint(-8, 10)))
            estado.registrar_lecturas_grafica()
            refrescar_todo()

    page.add(
        encabezado,
        ft.Divider(height=10, color=ft.Colors.WHITE12),
        ft.Row(
            [
                menu_lateral,
                ft.VerticalDivider(width=1, color=ft.Colors.WHITE12),
                ft.Column([contenedor_ventana], scroll=ft.ScrollMode.AUTO, expand=True),
            ],
            expand=True,
        ),
    )

    agregar_evento("Sistema Iniciado", "Panel de vigilancia listo y conectado en modo simulación.")
    refrescar_todo()
    page.run_task(ciclo_telemetria)


if __name__ == "__main__":
    ft.app(target=main)