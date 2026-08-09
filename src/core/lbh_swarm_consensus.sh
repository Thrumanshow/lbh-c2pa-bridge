#!/bin/bash
# ==============================================================================
# Protocolo HormigasAIS - Módulo de Consenso & Enjambre (LBH / C2PA / XOXO-BUS)
# Autor: Cristhiam Leonardo Hernández Quiñonez (LBH Architect)
# Motor: lbh_c2pa_native (Rust/PyO3 real) + SovereignSigner (Ed25519 real)
# ==============================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
cd "$REPO_ROOT"

echo -e "\033[1;32m[HormigasAIS]\033[0m Iniciando Orquestador de Consenso en Edge..."

if ! command -v python3 &> /dev/null; then
    echo -e "\033[1;31m[ERROR]\033[0m Python3 es requerido en Termux/Edge."
    exit 1
fi

echo "🔍 Escaneando archivos con lbh_c2pa_native (motor real, no simulado)..."

# Pasa los archivos como argumentos, o usa el default del script si no hay ninguno
python3 -m src.core.lbh_edge_processor "$@"

echo -e "\033[1;32m[OK]\033[0m Proceso de consenso distribuido finalizado."
