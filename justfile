resume:
    #!/bin/bash
    for dir in src tests; do
        if [ ! -d "$dir" ]; then
            continue
        fi

        out="${dir}-code.md"
        [ "$dir" = "src" ] && label="ARCHIVO" || label="TEST"

        echo "Procesando $dir -> $out..."
        rm -f "$out"

        # Pasamos label como variable de entorno temporal para que fd la lea sin romper las comillas simples
        ENV_LABEL="$label" fd . "$dir" -t f -E "__pycache__" -E "*.pyc" -E ".pytest_cache" -x bash -c '
            echo "## === $ENV_LABEL: $1 ==="
            echo "~~~python"
            cat "$1"
            echo "~~~"
            echo ""
        ' _ {} >> "$out"
    done
