function keepass() {
    echo keepass
    # 1. Definir rutas estratégicas
    local KEY_GPG="$HOME/taller/key/key.key.gpg"
    local DB_KDBX="$HOME/taller/key/keys.kdbx"

    # Directorio seguro en RAM (específico de tu usuario en Linux)
    local RAM_DIR="/run/user/$(id -u)/keepassxc-tmp"
    local KEY_RAM="$RAM_DIR/key.key"

    # 2. Crear el contenedor seguro en RAM con permisos restrictivos (solo tú lees/escribes)
    mkdir -p "$RAM_DIR"
    chmod 700 "$RAM_DIR"

    echo "🔐 Desencriptando factor de posesión con GPG..."
    # Desencriptar directo a la RAM de forma silenciosa
    if ! gpg --quiet --decrypt "$KEY_GPG" > "$KEY_RAM"; then
        echo "❌ Error: Contraseña GPG incorrecta o fallo en el descifrado."
        rm -rf "$RAM_DIR"
        return 1
    fi
    chmod 600 "$KEY_RAM"

    # 3. Trampa de Interrupción (Trap): Si presionas Ctrl+C, ejecuta la limpieza de inmediato
    trap 'echo "\n🛑 Interrupción detectada. Purgando RAM..."; rm -rf "$RAM_DIR"; trap - INT; return' INT

    echo "🚀 Abriendo KeePassXC gráfico..."
    echo "💡 Presiona Ctrl+C en esta terminal o cierra la app para destruir la llave en RAM."

    # 4. Lanzar KeePassXC vinculando la DB y la llave de la RAM
    # Se ejecuta en primer plano para bloquear la terminal intencionalmente
    keepassxc --keyfile "$KEY_RAM" "$DB_KDBX" &>/dev/null

    # 5. Protocolo de Limpieza Post-Cierre (Si cierras la app normalmente)
    echo "🧹 Cerrando sesión segura. Destruyendo llave en RAM..."
    rm -rf "$RAM_DIR"

    # Limpiar el trap para restaurar el comportamiento normal de Ctrl+C
    trap - INT
}
