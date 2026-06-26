# Helpers para el módulo descargar
# RUTA: $HOME/taller/aliases/_utils/descargar.sh

_descargar_validar_url() {
    if [ -z "$1" ]; then
        echo "❌ Error: Debes proporcionar la URL"
        echo "Uso: descargar <URL> [tipo] [calidad]"
        echo "Tipos: audio (predeterminado), video"
        return 1
    fi
    return 0
}

_descargar_obtener_opciones_audio() {
    echo "-f bestaudio --extract-audio --audio-format mp3 --audio-quality 0 --embed-thumbnail --embed-metadata"
}

_descargar_obtener_opciones_video() {
    local calidad="$1"
    case "$calidad" in
        alta)
            # Más flexible: primero intenta mejor calidad, luego va bajando
            echo "-f 'bestvideo[height<=1080]+bestaudio/bestvideo[height<=720]+bestaudio/bestvideo+bestaudio/best' --merge-output-format mp4"
            ;;
        media)
            echo "-f 'bestvideo[height<=720]+bestaudio/bestvideo[height<=480]+bestaudio/best' --merge-output-format mp4"
            ;;
        baja)
            echo "-f 'worstvideo+worstaudio/worst' --merge-output-format mp4"
            ;;
        *)
            # Simplemente el mejor disponible sin restricciones
            echo "-f 'bestvideo+bestaudio/best' --merge-output-format mp4"
            ;;
    esac
}

_descargar_es_playlist() {
    local url="$1"
    # Si la URL contiene 'list=' o 'playlist', se considera una lista de reproducción
    if [[ "$url" == *"/playlist"* || "$url" == *"list="* ]]; then
        return 0
    fi
    return 1
}
