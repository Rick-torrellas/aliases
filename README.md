instalar la aplicacion

# En tu .zshrc o .bashrc
# Ejecuta la generación en segundo plano para no ralentizar la apertura de la terminal
(uv run python /ruta/al/proyecto/src/main.py --generate-aliases &>/dev/null &)

# Carga los aliases (leerá la última versión generada)
source /ruta/al/proyecto/bin/adaptive_aliases.sh
