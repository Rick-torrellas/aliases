#!/usr/bin/env bash
# RUTA: $HOME/taller/aliases/index.sh
# Orquestador central de alias y funciones modulares

# 1. Definir la ruta base del proyecto de forma segura
_TALLER_DIR="$HOME/taller/aliases"
_TALLER_CORE="${_TALLER_DIR}/bin"
_TALLER_UTILS="${_TALLER_DIR}/_utils"

# 2. Cargar helpers desde _utils de forma segura antes del core
if [ -d "$_TALLER_UTILS" ]; then
    while IFS= read -r _helper; do
        if [ -r "$_helper" ]; then
            source "$_helper"
        fi
    done < <(find "$_TALLER_UTILS" -type f -name "*.sh" 2>/dev/null)
    unset _helper
fi

# 3. Cargar alias estáticos simples de forma tradicional

# 4. Cargador dinámico recursivo de funciones complejas (Modulares)
if [ -d "$_TALLER_CORE" ]; then
    # Usamos find para buscar archivos .sh en todas las subcarpetas.
    # -type f: Solo archivos regulares.
    # -name "*.sh": Que terminen en .sh.
    while IFS= read -r _script; do
        # Verificar que el archivo sea legible antes de hacer el source
        if [ -r "$_script" ]; then
            source "$_script"
        fi
    done < <(find "$_TALLER_CORE" -type f -name "*.sh" 2>/dev/null)

    # Limpiar la variable temporal
    unset _script
fi

# Exportar variables de entorno globales de tu suite si las necesitas
export ESCUCHADO_ROOT_DIR="${HOME}/.escuchado"
