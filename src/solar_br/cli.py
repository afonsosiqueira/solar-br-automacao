import argparse
import csv
import json
from pathlib import Path

from .core import Carga, plano


def main() -> None:
    parser = argparse.ArgumentParser(description="Simula um plano de cargas com excedente solar")
    parser.add_argument("csv", help="CSV com as colunas geracao_w e consumo_w")
    parser.add_argument("--cargas", required=True, help="Arquivo JSON com a lista de cargas")
    parser.add_argument("--margem-w", type=float, default=100, help="Reserva em watts (padrão: 100)")
    args = parser.parse_args()

    try:
        dados = json.loads(Path(args.cargas).read_text(encoding="utf-8"))
        if not isinstance(dados, list) or not all(isinstance(item, dict) for item in dados):
            raise ValueError("O JSON de cargas deve conter uma lista de objetos")
        cargas = [Carga(**item) for item in dados]
        with open(args.csv, newline="", encoding="utf-8-sig") as arquivo:
            leitor = csv.DictReader(arquivo, strict=True)
            if not {"geracao_w", "consumo_w"}.issubset(leitor.fieldnames or []):
                raise ValueError("O CSV precisa das colunas geracao_w e consumo_w")
            ultima = None
            for ultima in leitor:
                pass
        if ultima is None:
            raise ValueError("O CSV não contém leituras")
        resultado = plano(float(ultima["geracao_w"]), float(ultima["consumo_w"]), cargas, args.margem_w)
        print(json.dumps(resultado, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, csv.Error) as erro:
        parser.error(str(erro))


if __name__ == "__main__":
    main()
