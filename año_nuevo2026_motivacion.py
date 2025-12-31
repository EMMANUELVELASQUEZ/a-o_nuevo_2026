import time
import sys
from typing import List

class Manifesto2026:
    """
    Clase principal que define la arquitectura mental para el nuevo año.
    """
    SYSTEM_CONFIG = {
        1: "El éxito no es un booleano (True/False),\n   es un bucle 'while' que requiere persistencia.",
        
        2: "Los errores (Exceptions) no son fracasos,\n   son solo manejo de flujo no esperado.\n   Atrápalos, manéjalos y sigue ejecutando.",
        
        3: "Nunca dejes de aprender.\n   El mundo se actualiza diario, tu cerebro también debería."
    }

    def execute_boot_sequence(self):
        print("\n⚡ INICIANDO PROTOCOLO DE MENTALIDAD 2026...\n")
        
        for step, rule in self.SYSTEM_CONFIG.items():
       
            print(f"[LOADING RULE {step}]:")
            self.typewriter_effect(f"   {rule}\n")
            time.sleep(0.5)

        print("\n>>> CONFIGURACIÓN CARGADA. AÑO NUEVO LISTO.")

    def typewriter_effect(self, text: str):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.03)

if __name__ == "__main__":
    system = Manifesto2026()
    try:
        system.execute_boot_sequence()
    except KeyboardInterrupt:
        print("\n Salida forzada.")
