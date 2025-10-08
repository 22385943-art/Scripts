#!/usr/bin/env python3
import argparse
import sys
import json
from pathlib import Path
import pandas as pd


def main():
parser = argparse.ArgumentParser(
description="Filtra pedidos y genera un resumen de KPIs."
)
# TODO: añade argumentos:
# --input (obligatorio), --outdir (por defecto 'outputs'),
# --start, --end, --country,
# --summary-format (choices: txt, json; default=txt),
# --export-filtered (flag)
### ...AÑADE 6 ARGUMENTOS AQUI COMO ESE DE ABAJO
parser.add_argument("--export-filtered", action="store_true",
help="Guardar CSV con pedidos filtrados.")
parser.add_argument("--input", required="true",
help="Guardar CSV con pedidos filtrados.")
parser.add_argument("--start",
help="Fecha de inicio para filtrar pedidos (YYYY-MM-DD).")
parser.add_argument("--end",
help="Fecha de fin para filtrar pedidos (YYYY-MM-DD).")
parser.add_argument("--country",
help="Código del país para filtrar pedidos.")
parser.add_argument("--summary-format", choices=["txt", "json"], default="txt",
help="Formato de resumen de KPIs (txt o json).")

args = parser.parse_args()
print("[INFO] Args:", args) # TEMP: borra al finalizar
# TODO: el resto del script irá aquí
sys.exit(0)
if __name__ == "__main__":
main()