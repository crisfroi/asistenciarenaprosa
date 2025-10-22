import configparser
import os
import sys

# La ruta base se define como la ubicación de este script.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Nombre del archivo de configuración.
CONFIG_FILENAME = 'set.conf' 

class readConf(object):
    
    def _read_config(self):
        """Función interna para leer y verificar el archivo de configuración."""
        
        # Construye la ruta de forma multiplataforma: BASE_DIR/set.conf
        config_path = os.path.join(BASE_DIR, CONFIG_FILENAME)
        
        config = configparser.ConfigParser()
        
        # Lee el archivo de configuración
        files_read = config.read(config_path, encoding="utf-8")
        
        # Comprobación de Error Crítica: evita el NoSectionError
        if not files_read:
            raise FileNotFoundError(
                f"ERROR: El archivo '{CONFIG_FILENAME}' no se encontró o no se pudo leer. "
                f"Ruta intentada: {config_path}. "
                f"Asegúrese de que '{CONFIG_FILENAME}' esté en la misma carpeta que este script."
            )
        return config

    # --- Métodos de la clase ---

    def GetwebsocketParam(self):
        config = self._read_config()
        val = config.get('websocket', 'port')
        return val

    def GetDBParam(self):
        config = self._read_config()
        url = config.get('db', 'url')
        print(url)
        return url

    # Se eliminó la función GetUploadParam según tu solicitud.

if __name__ == "__main__":
    read = readConf()
    try:
        print("Puerto WebSocket:", read.GetwebsocketParam())
        print("URL de Base de Datos:", read.GetDBParam())
    except Exception as e:
        print(f"Error al iniciar: {e}")
