# main.py (En la raíz del proyecto)
import os
import sys

# Asegurar que el directorio raíz del proyecto esté en el sys.path para poder importar la carpeta 'src'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.configuration.frameworkConfiguration import bootstrap_and_run

if __name__ == "__main__":
    bootstrap_and_run()

