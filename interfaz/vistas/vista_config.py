import flet as ft
from modelo.estado import EstadoSistema


def construir_vista_config(estado: EstadoSistema, on_activar_alarma, on_registrar_evento, on_refrescar_todo):
    input_umbral_gas = ft.TextField(
        label="Límite de Humo/Gas (entre 100 y 4095)",
        helper_text="Cuando el sensor supere este número, sonará la alarma roja.",
        value=str(estado.umbral_gas),
        keyboard_type=ft.KeyboardType.NUMBER,
        prefix_icon=ft.Icons.AIR,
        width=360,
    )

    input_umbral_intrusion = ft.TextField(
        label="Sensibilidad de Intrusión (entre 10% y 100%)",
        helper_text="Cuando el movimiento supere este porcentaje, sonará la alarma naranja.",
        value=str(estado.umbral_intrusion),
        keyboard_type=ft.KeyboardType.NUMBER,
        prefix_icon=ft.Icons.SENSORS_ROUNDED,
        width=360,
    )

    dropdown_tono = ft.Dropdown(
        label="Tipo de Sonido de la Sirena",
        helper_text="Elige qué tan agudo sonará el aviso comunitario.",
        value=str(estado.frecuencia_hz),
        options=[
            ft.dropdown.Option("1000", "Suave (1000 Hz) - Aviso preventivo"),
            ft.dropdown.Option("1500", "Medio (1500 Hz) - Emergencia general"),
            ft.dropdown.Option("2200", "Agudo (2200 Hz) - Evacuación urgente"),
        ],
        width=360,
    )

    txt_feedback = ft.Text("", size=13, weight=ft.FontWeight.W_600)

    def guardar_cambios(e):
        try:
            nuevo_gas = int(input_umbral_gas.value)
            nueva_intrusion = int(input_umbral_intrusion.value)

            if not (100 <= nuevo_gas <= 4095):
                txt_feedback.value = "Por favor escribe un límite de gas entre 100 y 4095."
                txt_feedback.color = ft.Colors.RED_400
                on_refrescar_todo()
                return

            if not (10 <= nueva_intrusion <= 100):
                txt_feedback.value = "Por favor escribe un porcentaje de intrusión entre 10 y 100."
                txt_feedback.color = ft.Colors.RED_400
                on_refrescar_todo()
                return

            estado.umbral_gas = nuevo_gas
            estado.umbral_intrusion = nueva_intrusion
            estado.frecuencia_hz = int(dropdown_tono.value)

            txt_feedback.value = f"¡Cambios guardados! Límite Gas: {nuevo_gas} | Límite Intrusión: {nueva_intrusion}% | Sonido: {estado.frecuencia_hz} Hz"
            txt_feedback.color = ft.Colors.GREEN_400
            on_registrar_evento(
                "Configuración Guardada",
                f"Nuevos límites -> Gas: {nuevo_gas} | Intrusión: {nueva_intrusion}% | Tono: {estado.frecuencia_hz} Hz",
            )

            # Verificar si con los nuevos límites ya se debe disparar alguna alerta
            if estado.nivel_gas >= estado.umbral_gas:
                on_activar_alarma("GAS", f"El nivel actual ({estado.nivel_gas}) supera el nuevo límite ({estado.umbral_gas})")
            elif estado.nivel_intrusion >= estado.umbral_intrusion:
                on_activar_alarma("INTRUSION", f"La actividad actual ({estado.nivel_intrusion}%) supera el nuevo límite ({estado.umbral_intrusion}%)")

            on_refrescar_todo()
        except ValueError:
            txt_feedback.value = "Error: Escribe únicamente números enteros sin letras ni puntos."
            txt_feedback.color = ft.Colors.RED_400
            on_refrescar_todo()

    card_formulario = ft.Container(
        content=ft.Column(
            [
                ft.Row([ft.Icon(ft.Icons.TUNE_ROUNDED, color=ft.Colors.TEAL_300), ft.Text("Ajuste de Límites y Sonido", size=17, weight=ft.FontWeight.BOLD)]),
                ft.Text(
                    "Modifica qué tan sensible debe ser cada detector antes de encender la sirena del barrio.",
                    size=12,
                    color=ft.Colors.WHITE70,
                ),
                ft.Divider(height=10, color=ft.Colors.WHITE12),
                ft.Row([input_umbral_gas, input_umbral_intrusion], wrap=True, spacing=20),
                dropdown_tono,
                txt_feedback,
                ft.ElevatedButton(
                    "Guardar Configuración",
                    icon=ft.Icons.SAVE_ROUNDED,
                    bgcolor=ft.Colors.TEAL_700,
                    color=ft.Colors.WHITE,
                    height=45,
                    on_click=guardar_cambios,
                ),
            ],
            spacing=14,
        ),
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=20,
        border_radius=12,
    )

    vista = ft.Column(
        [
            ft.Text("Configuración de Parámetros", size=19, weight=ft.FontWeight.BOLD),
            ft.Text("Personaliza los valores de disparo de ambas alarmas de forma sencilla.", size=13, color=ft.Colors.WHITE70),
            card_formulario,
        ],
        spacing=14,
    )
    return vista