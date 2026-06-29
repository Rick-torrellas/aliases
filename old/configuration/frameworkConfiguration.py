import sys

from src.configuration.dependencyInjectionWiring import DependencyContainer

# PATRÓN: Framework Configuration (Configuración de Entorno / Bootstrapper)
# Explicación: Es el punto de arranque definitivo (Bootstrap) del hexágono. Inicializa el entorno,
# puede cargar variables u opciones globales, manda a construir el grafo de dependencias
# y gatilla la ejecución del sistema pasándole el control al adaptador primario de la terminal.

def bootstrap_and_run() -> None:
    """
    Arranca la infraestructura base de la aplicación adaptativa.
    Este método actúa como el puente final que se llamaría desde el `main.py` de la raíz.
    """
    # 1. Mensaje de diagnóstico del sistema (Configuración / Log de arranque de la Shell)
    # En una app real, aquí se configurarían los interceptores de señales (Ctrl+C), loggers, etc.
    print("⚡ [Adaptative Shell System v1.0.0 initialized] ⚡")
    print("--------------------------------------------------")

    try:
        # 2. Inicializar el contenedor que realiza el alambrado (Wiring)
        container = DependencyContainer()

        # 3. Obtener el adaptador de entrada de la consola
        cli_adapter = container.get_cli_adapter()

        # 4. Ceder el control de la ejecución del hilo principal al adaptador primario
        cli_adapter.run_from_sys_args()

    except Exception as bootstrap_error:
        print(f"❌ Error crítico durante el arranque de la configuración: {bootstrap_error}")
        sys.exit(1)
