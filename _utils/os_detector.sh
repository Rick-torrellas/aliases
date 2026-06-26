# En: $HOME/taller/aliases/_utils/os_detector.sh

#!/usr/bin/env bash
# Detector de sistema operativo con soporte para Termux

_detect_os() {
    case "$(uname -s)" in
        Linux*)
            # Detectar si estamos en Termux
            if [ -d "/data/data/com.termux" ] || [ -n "$TERMUX_VERSION" ] || [ -f "/data/data/com.termux/files/usr/bin/termux-info" ]; then
                echo "termux"
            else
                echo "linux"
            fi
            ;;
        Darwin*)    echo "macos";;
        CYGWIN*|MINGW*|MSYS*) echo "windows";;
        *)          echo "unknown";;
    esac
}

_detect_distro() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        echo "$ID"
    else
        echo "unknown"
    fi
}

# Detectar si es Termux por múltiples métodos
_is_termux() {
    # Método 1: Directorio específico de Termux
    [ -d "/data/data/com.termux" ] && return 0

    # Método 2: Variable de entorno de Termux
    [ -n "$TERMUX_VERSION" ] && return 0

    # Método 3: Comando específico de Termux
    command -v termux-info &>/dev/null && return 0

    # Método 4: Verificar si existe el directorio de archivos de Termux
    [ -f "/data/data/com.termux/files/usr/bin/termux-info" ] && return 0

    return 1
}

# Inicializar variables globales de OS
export TALLER_OS="$(_detect_os)"
export TALLER_DISTRO="$(_detect_distro)"
export TALLER_IS_LINUX=false
export TALLER_IS_MACOS=false
export TALLER_IS_WINDOWS=false
export TALLER_IS_TERMUX=false

# Establecer banderas booleanas
case "$TALLER_OS" in
    linux)
        export TALLER_IS_LINUX=true
        ;;
    macos)
        export TALLER_IS_MACOS=true
        ;;
    windows)
        export TALLER_IS_WINDOWS=true
        ;;
    termux)
        export TALLER_IS_TERMUX=true
        # En Termux, también consideramos que es Linux para compatibilidad
        export TALLER_IS_LINUX=true
        ;;
esac

# Función de utilidad para verificar OS actual
is_os() {
    local target_os="$1"
    [[ "$TALLER_OS" == "$target_os" ]]
}

# Función específica para verificar Termux
is_termux() {
    [[ "$TALLER_IS_TERMUX" == "true" ]]
}

# Función para obtener información detallada de Termux
get_termux_info() {
    if is_termux; then
        echo "Termux Version: ${TERMUX_VERSION:-unknown}"
        echo "Android API: ${ANDROID_API:-unknown}"
        echo "Device Architecture: $(uname -m)"
    else
        echo "Not running in Termux"
    fi
}
