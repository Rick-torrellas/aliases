# ==============================================================================
# Función Envoltura (Wrapper) Suprema para Chezmoi (RAM Dinámica)
# ==============================================================================
chezmoi() {
    # Lista de comandos que necesitan leer las plantillas y la base de datos
    if [[ "$1" == "apply" || "$1" == "diff" || "$1" == "status" || "$1" == "managed" ]]; then
        
        local KEY_FILE=""
        local KEY_GPG="$HOME/taller/key/key.key.gpg"

        # 1. Detectar el entorno y definir la ruta en RAM idéntica a la plantilla
        if [[ -d "/data/data/com.termux" ]]; then
            # Entorno Android (Termux)
            KEY_FILE="${TMPDIR}/key.key"
        else
            # Entorno Linux estándar (Arch/NixOS)
            KEY_FILE="/run/user/$(id -u)/key.key"
        fi

        # Asegurar que el directorio contenedor exista (relevante para entornos RAM dinámicos)
        mkdir -p "$(dirname "$KEY_FILE")"

        # 2. Descifrar la llave directamente a la memoria RAM
        if [[ -f "$KEY_GPG" ]]; then
            echo "🔓 [Wrapper] Comando '$1' detectado. Descifrando llave a RAM ($KEY_FILE)..."
            gpg --decrypt --quiet "$KEY_GPG" > "$KEY_FILE"
            chmod 600 "$KEY_FILE"
        else
            echo "⚠️ [Wrapper] Error: No se encontró el archivo cifrado en $KEY_GPG"
            return 1
        fi

        # 3. Ejecutar el comando real de Chezmoi con los argumentos pasados
        command chezmoi "$@"

        # 4. Purga absoluta e inmediata de la memoria RAM
        echo "🧼 [Wrapper] Purgando llave de la memoria RAM..."
        if [[ -f "$KEY_FILE" ]]; then
            rm -f "$KEY_FILE"
        fi

    else
        # Comandos que no requieren descifrado pasan directo
        command chezmoi "$@"
    fi
}