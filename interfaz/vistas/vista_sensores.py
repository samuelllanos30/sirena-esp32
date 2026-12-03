from typing import Callable, List, Tuple
import flet as ft
from modelo.estado import EstadoSistema


def _crear_grafica_sensor(
    historial: List[Tuple[int, int]],
    color: str,
    max_y: int,
    labels_size: int,
) -> ft.LineChart:
    """Construye una gráfica de línea en tiempo real para telemetría de sensores."""
    return ft.LineChart(
        data_series=[
            ft.LineChartData(
                data_points=[ft.LineChartDataPoint(x, y) for x, y in historial],
                stroke_width=3,
                color=color,
                curved=True,
                below_line_bgcolor=ft.Colors.with_opacity(0.15, color),
            )
        ],
        min_y=0,
        max_y=max_y,
        height=150,
        expand=True,
        left_axis=ft.ChartAxis(labels_size=labels_size),
        tooltip_bgcolor=ft.Colors.BLUE_GREY_800,
    )


def construir_vista_sensores(
    estado: EstadoSistema,
    on_activar_alarma: Callable[[str, str], None],
    on_registrar_evento: Callable[[str, str], None],
    on_refrescar_todo: Callable[[], None],
) -> Tuple[ft.Column, Callable[[], None]]:
    """Construye la vista de monitoreo en vivo y simulación de sensores."""
    # --- ELEMENTOS SENSOR 1: GAS / HUMO ---
    txt_gas_valor = ft.Text(f"{estado.nivel_gas} unidades", size=24, weight=ft.FontWeight.BOLD)
    txt_gas_estado = ft.Text("Aire limpio y seguro", color=ft.Colors.GREEN_400, weight=ft.FontWeight.W_600)
    txt_gas_umbral = ft.Text(f"Límite: {estado.umbral_gas}", size=12, color=ft.Colors.WHITE54)
    barra_gas = ft.ProgressBar(value=estado.nivel_gas / 4095, height=12, color=ft.Colors.GREEN_400, border_radius=8)
    grafica_gas = _crear_grafica_sensor(estado.historial_gas, ft.Colors.CYAN_400, max_y=4100, labels_size=40)

    def mover_slider_gas(e):
        estado.auto_gas = False
        switch_gas.value = False
        estado.nivel_gas = int(e.control.value)
        if estado.nivel_gas >= estado.umbral_gas:
            on_activar_alarma("GAS", f"Nivel alto de humo/gas ({estado.nivel_gas} unidades)")
        on_refrescar_todo()

    def cambiar_auto_gas(e):
        estado.auto_gas = e.control.value
        texto = "activada" if estado.auto_gas else "en modo prueba manual"
        on_registrar_evento("Sensor de Humo/Gas", f"Lectura automática {texto}")
        on_refrescar_todo()

    slider_gas = ft.Slider(
        min=0,
        max=4095,
        divisions=81,
        value=estado.nivel_gas,
        label="{value}",
        tooltip="Desliza para simular concentración de humo o gas (0 a 4095 ADC)",
        on_change=mover_slider_gas,
    )
    switch_gas = ft.Switch(
        label="Simulación automática cada 2 segundos",
        value=estado.auto_gas,
        tooltip="Alterna entre lectura automática simulada y control deslizante manual",
        on_change=cambiar_auto_gas,
    )

    card_gas = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Row([ft.Icon(ft.Icons.AIR, color=ft.Colors.CYAN_300), ft.Text("1. Detector de Humo y Gas", size=17, weight=ft.FontWeight.BOLD)]),
                        txt_gas_umbral,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(
                    "Mide si hay presencia de humo o fuga de gas en el ambiente. Si supera el límite permitido, enciende la alarma roja.",
                    size=12,
                    color=ft.Colors.WHITE70,
                ),
                ft.Row([txt_gas_valor, txt_gas_estado], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                barra_gas,
                ft.Text("Comportamiento reciente en tiempo real:", size=12, color=ft.Colors.WHITE70),
                grafica_gas,
                ft.Divider(height=8, color=ft.Colors.WHITE12),
                ft.Text("Prueba manual (desliza hacia la derecha para simular humo):", size=12, weight=ft.FontWeight.W_600),
                slider_gas,
                switch_gas,
            ],
            spacing=8,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=18,
        border_radius=12,
        expand=True,
    )

    # --- ELEMENTOS SENSOR 2: INTRUSIÓN / MOVIMIENTO ---
    txt_int_valor = ft.Text(f"{estado.nivel_intrusion}%", size=24, weight=ft.FontWeight.BOLD)
    txt_int_estado = ft.Text("Perímetro tranquilo", color=ft.Colors.GREEN_400, weight=ft.FontWeight.W_600)
    txt_int_umbral = ft.Text(f"Límite: {estado.umbral_intrusion}%", size=12, color=ft.Colors.WHITE54)
    barra_int = ft.ProgressBar(value=estado.nivel_intrusion / 100, height=12, color=ft.Colors.GREEN_400, border_radius=8)
    grafica_intrusion = _crear_grafica_sensor(estado.historial_intrusion, ft.Colors.AMBER_400, max_y=105, labels_size=35)

    def mover_slider_intrusion(e):
        estado.auto_intrusion = False
        switch_intrusion.value = False
        estado.nivel_intrusion = int(e.control.value)
        if estado.nivel_intrusion >= estado.umbral_intrusion:
            on_activar_alarma("INTRUSION", f"Movimiento sospechoso detectado ({estado.nivel_intrusion}% de actividad)")
        on_refrescar_todo()

    def cambiar_auto_intrusion(e):
        estado.auto_intrusion = e.control.value
        texto = "activada" if estado.auto_intrusion else "en modo prueba manual"
        on_registrar_evento("Sensor de Intrusión", f"Vigilancia automática {texto}")
        on_refrescar_todo()

    slider_intrusion = ft.Slider(
        min=0,
        max=100,
        divisions=50,
        value=estado.nivel_intrusion,
        label="{value}%",
        tooltip="Desliza para simular porcentaje de actividad en el perímetro (0% a 100%)",
        on_change=mover_slider_intrusion,
    )
    switch_intrusion = ft.Switch(
        label="Simulación automática cada 2 segundos",
        value=estado.auto_intrusion,
        tooltip="Alterna entre vigilancia automática simulada y control deslizante manual",
        on_change=cambiar_auto_intrusion,
    )

    card_intrusion = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Row([ft.Icon(ft.Icons.SENSORS_ROUNDED, color=ft.Colors.AMBER_300), ft.Text("2. Detector de Intrusión Perimetral", size=17, weight=ft.FontWeight.BOLD)]),
                        txt_int_umbral,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(
                    "Vigila movimientos no autorizados en zonas restringidas o puertas comunales. Dispara la alerta naranja de seguridad.",
                    size=12,
                    color=ft.Colors.WHITE70,
                ),
                ft.Row([txt_int_valor, txt_int_estado], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                barra_int,
                ft.Text("Actividad de movimiento en tiempo real:", size=12, color=ft.Colors.WHITE70),
                grafica_intrusion,
                ft.Divider(height=8, color=ft.Colors.WHITE12),
                ft.Text("Prueba manual (desliza para simular ingreso no autorizado):", size=12, weight=ft.FontWeight.W_600),
                slider_intrusion,
                switch_intrusion,
            ],
            spacing=8,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=18,
        border_radius=12,
        expand=True,
    )

    def actualizar_sensores():
        # Actualizar Gas
        txt_gas_valor.value = f"{estado.nivel_gas} unidades"
        txt_gas_umbral.value = f"Límite: {estado.umbral_gas}"
        barra_gas.value = min(max(estado.nivel_gas / 4095, 0.0), 1.0)
        slider_gas.value = estado.nivel_gas
        grafica_gas.data_series[0].data_points = [ft.LineChartDataPoint(x, y) for x, y in estado.historial_gas]

        if estado.nivel_gas >= estado.umbral_gas:
            barra_gas.color = ft.Colors.RED_500
            txt_gas_estado.value = f"¡PELIGRO! Superó el límite ({estado.umbral_gas})"
            txt_gas_estado.color = ft.Colors.RED_400
        elif estado.nivel_gas >= estado.umbral_gas * 0.75:
            barra_gas.color = ft.Colors.AMBER_400
            txt_gas_estado.value = "Precaución: Nivel subiendo"
            txt_gas_estado.color = ft.Colors.AMBER_300
        else:
            barra_gas.color = ft.Colors.GREEN_400
            txt_gas_estado.value = "Aire limpio y seguro"
            txt_gas_estado.color = ft.Colors.GREEN_400

        # Actualizar Intrusión
        txt_int_valor.value = f"{estado.nivel_intrusion}%"
        txt_int_umbral.value = f"Límite: {estado.umbral_intrusion}%"
        barra_int.value = min(max(estado.nivel_intrusion / 100, 0.0), 1.0)
        slider_intrusion.value = estado.nivel_intrusion
        grafica_intrusion.data_series[0].data_points = [ft.LineChartDataPoint(x, y) for x, y in estado.historial_intrusion]

        if estado.nivel_intrusion >= estado.umbral_intrusion:
            barra_int.color = ft.Colors.DEEP_ORANGE_500
            txt_int_estado.value = f"¡INTRUSO DETECTADO! (Límite {estado.umbral_intrusion}%)"
            txt_int_estado.color = ft.Colors.AMBER_300
        elif estado.nivel_intrusion >= estado.umbral_intrusion * 0.75:
            barra_int.color = ft.Colors.AMBER_400
            txt_int_estado.value = "Precaución: Movimiento cercano"
            txt_int_estado.color = ft.Colors.AMBER_300
        else:
            barra_int.color = ft.Colors.GREEN_400
            txt_int_estado.value = "Perímetro tranquilo"
            txt_int_estado.color = ft.Colors.GREEN_400

    vista = ft.Column(
        [
            ft.Text("Monitoreo de Sensores en Vivo", size=19, weight=ft.FontWeight.BOLD),
            ft.Text(
                "Aquí puedes ver las gráficas de ambos sensores en tiempo real o mover los controles deslizantes para simular una emergencia.",
                size=13,
                color=ft.Colors.WHITE70,
            ),
            ft.Row([card_gas, card_intrusion], spacing=16, vertical_alignment=ft.CrossAxisAlignment.START),
        ],
        spacing=12,
    )
    return vista, actualizar_sensores