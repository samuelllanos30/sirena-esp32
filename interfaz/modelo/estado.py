from datetime import datetime
from typing import List, Tuple


class EstadoSistema:
    """Almacena los datos y el estado actual de la Sirena Comunitaria."""

    MAX_PUNTOS_GRAFICA: int = 15
    UMBRAL_GAS_DEFAULT: int = 2500
    UMBRAL_INTRUSION_DEFAULT: int = 70
    FRECUENCIA_HZ_DEFAULT: int = 1500

    def __init__(self):
        # Estado general de la alarma
        self.sirena_activa: bool = False
        self.tipo_alarma: str = "NINGUNA"  # "NINGUNA", "GAS", "INTRUSION"
        self.motivo_alarma: str = "Todo en calma"
        self.sector: str = "Sector Centro - Parque Principal"

        # Sensor 1: Gas y Humo (escala 0 a 4095)
        self.nivel_gas: int = 750
        self.umbral_gas: int = self.UMBRAL_GAS_DEFAULT
        self.auto_gas: bool = True
        self.historial_gas: List[Tuple[int, int]] = [
            (i, 750) for i in range(self.MAX_PUNTOS_GRAFICA)
        ]

        # Sensor 2: Intrusión / Movimiento Perimetral (escala 0 a 100%)
        self.nivel_intrusion: int = 12
        self.umbral_intrusion: int = self.UMBRAL_INTRUSION_DEFAULT
        self.auto_intrusion: bool = True
        self.historial_intrusion: List[Tuple[int, int]] = [
            (i, 12) for i in range(self.MAX_PUNTOS_GRAFICA)
        ]

        # Configuración de sonido de la sirena
        self.frecuencia_hz: int = self.FRECUENCIA_HZ_DEFAULT
        self.contador_tiempo: int = self.MAX_PUNTOS_GRAFICA

    def registrar_lecturas_grafica(self) -> None:
        """Agrega un nuevo punto a las gráficas manteniendo los últimos 15 datos."""
        self.contador_tiempo += 1
        self.historial_gas.append((self.contador_tiempo, self.nivel_gas))
        self.historial_intrusion.append((self.contador_tiempo, self.nivel_intrusion))

        if len(self.historial_gas) > self.MAX_PUNTOS_GRAFICA:
            self.historial_gas.pop(0)
        if len(self.historial_intrusion) > self.MAX_PUNTOS_GRAFICA:
            self.historial_intrusion.pop(0)

    def obtener_hora_actual(self) -> str:
        return datetime.now().strftime("%H:%M:%S")
    def hay_alerta_gas(self) -> bool:
        """Indica si la concentración de humo/gas supera el umbral configurado."""
        return self.nivel_gas > self.umbral_gas

    def hay_alerta_intrusion(self) -> bool:
        """Indica si el nivel de intrusión perimetral supera el umbral configurado."""
        return self.nivel_intrusion > self.umbral_intrusion

    def restaurar_umbrales_default(self) -> None:
        """Restablece los umbrales y la frecuencia de sirena a sus valores iniciales."""
        self.umbral_gas = self.UMBRAL_GAS_DEFAULT
        self.umbral_intrusion = self.UMBRAL_INTRUSION_DEFAULT
        self.frecuencia_hz = self.FRECUENCIA_HZ_DEFAULT
    def to_dict(self) -> dict:
        """Serializa el estado actual del sistema para telemetría MQTT o diagnóstico."""
        return {
            "sector": self.sector,
            "sirena_activa": self.sirena_activa,
            "tipo_alarma": self.tipo_alarma,
            "motivo_alarma": self.motivo_alarma,
            "gas": {"valor": self.nivel_gas, "umbral": self.umbral_gas},
            "intrusion": {"valor": self.nivel_intrusion, "umbral": self.umbral_intrusion},
            "frecuencia_hz": self.frecuencia_hz,
            "timestamp": self.obtener_hora_actual(),
        }