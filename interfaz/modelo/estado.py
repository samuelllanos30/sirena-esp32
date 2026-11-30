from datetime import datetime
from typing import List, Tuple


class EstadoSistema:
    """Almacena los datos y el estado actual de la Sirena Comunitaria."""

    def __init__(self):
        # Estado general de la alarma
        self.sirena_activa: bool = False
        self.tipo_alarma: str = "NINGUNA"  # "NINGUNA", "GAS", "INTRUSION"
        self.motivo_alarma: str = "Todo en calma"
        self.sector: str = "Sector Centro - Parque Principal"

        # Sensor 1: Gas y Humo (escala 0 a 4095)
        self.nivel_gas: int = 750
        self.umbral_gas: int = 2500
        self.auto_gas: bool = True
        self.historial_gas: List[Tuple[int, int]] = [(i, 750) for i in range(15)]

        # Sensor 2: Intrusión / Movimiento Perimetral (escala 0 a 100%)
        self.nivel_intrusion: int = 12
        self.umbral_intrusion: int = 70
        self.auto_intrusion: bool = True
        self.historial_intrusion: List[Tuple[int, int]] = [(i, 12) for i in range(15)]

        # Configuración de sonido de la sirena
        self.frecuencia_hz: int = 1500
        self.contador_tiempo: int = 15

    def registrar_lecturas_grafica(self):
        """Agrega un nuevo punto a las gráficas manteniendo los últimos 15 datos."""
        self.contador_tiempo += 1
        self.historial_gas.append((self.contador_tiempo, self.nivel_gas))
        self.historial_intrusion.append((self.contador_tiempo, self.nivel_intrusion))

        if len(self.historial_gas) > 15:
            self.historial_gas.pop(0)
        if len(self.historial_intrusion) > 15:
            self.historial_intrusion.pop(0)

    def obtener_hora_actual(self) -> str:
        return datetime.now().strftime("%H:%M:%S")