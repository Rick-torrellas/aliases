# ==============================================================================
# Automatización de Desbloqueo Seguro para KeePassXC (RAM + Auto-destrucción)
# ==============================================================================
keys() {
    echo keys.sg
    local KEY_FILE=""
    local KEY_GPG="$HOME/taller/key/key.key.gpg"
    local DB_FILE="$HOME/taller/key/keys.kdbx"

    # 1. Detectar el entorno para la ruta en RAM
    if [[ -d "/data/data/com.termux" ]]; then
        KEY_FILE="${TMPDIR}/key.key"
    else
        KEY_FILE="/run/user/$(id -u)/key.key"
    fi

    if [[ ! -f "$DB_FILE" ]]; then
        echo "⚠️  Error: No se encontró la base de datos en $DB_FILE"
        return 1
    fi

    # 2. Descifrar la llave maestra .key a la RAM primero
    if [[ -f "$KEY_GPG" ]]; then
        echo "🔓 Descifrando llave de hardware a RAM..."
        mkdir -p "$(dirname "$KEY_FILE")"
        if ! gpg --decrypt --quiet "$KEY_GPG" > "$KEY_FILE"; then
            echo "❌ Error: Falló el descifrado GPG de la llave."
            return 1
        fi
        chmod 600 "$KEY_FILE"
    else
        echo "⚠️  Error: No se encontró $KEY_GPG"
        return 1
    fi

    # 3. Abrir la base de datos de manera interactiva real
    echo "🗄️  Iniciando sesión interactiva de KeePassXC..."
    echo "💡 (Te pedirá la contraseña de la DB a continuación)"
    echo "------------------------------------------------------"

    # Al quitar el echo y la tubería, keepassxc-cli toma el control total de la tty.
    # Te pedirá la contraseña directamente en su propio prompt seguro y se quedará abierto.
    keepassxc-cli open "$DB_FILE" --key-file "$KEY_FILE"

    # 4. El script se pausa aquí hasta que escribas 'quit' o 'exit' dentro de keys>
    # En cuanto sales, se ejecuta la purga táctica inmediata:
    echo "------------------------------------------------------"
    echo "🧼 Purgando residuos de memoria y RAM física..."
    if [[ -f "$KEY_FILE" ]]; then
        rm -f "$KEY_FILE"
    fi
    echo "🤖 Sistema protegido de nuevo. Operación terminada."
}
