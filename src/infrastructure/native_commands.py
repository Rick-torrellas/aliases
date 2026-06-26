# Comandos nativos del sistema que vienen incluidos "de fábrica"

NATIVE_DATA = {
    "sys": {
        "trigger_alias": "sys",
        "description": "Comandos nativos de utilidad del sistema operativo",
        "execution_template": "",
        "sub_commands": [
            {
                "name": "update",
                "description": "Actualiza los paquetes del sistema",
                "execution_template": "sudo pacman -Syu",
                "arguments": []
            },
            {
                "name": "clean",
                "description": "Limpia la caché de paquetes de pacman",
                "execution_template": "sudo pacman -Scc",
                "arguments": []
            }
        ]
    }
    # Aquí puedes listar todos los comandos base que quieras que tu app tenga por defecto
}
