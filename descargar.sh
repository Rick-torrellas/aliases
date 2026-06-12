descargar() {
    if [ -z "$1" ]; then
        echo "❌ Error: Debes proporcionar la URL de la playlist"
        echo "Uso: descargar <URL_DE_PLAYLIST>"
        return 1
    fi

    yt-dlp -f bestaudio \
           --extract-audio \
           --audio-format mp3 \
           --audio-quality 0 \
           --embed-thumbnail \
           --embed-metadata \
           -o "%(playlist_index)s - %(title)s.%(ext)s" \
           "$1"
}
