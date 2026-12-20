import argparse, csv, json
from pathlib import Path
from .core import Carga, plano

def main() -> None:
    p = argparse.ArgumentParser(description="Plano dry-run de cargas com excedente solar")
    p.add_argument("csv")
    p.add_argument("--cargas", required=True)
    p.add_argument("--margem-w", type=float, default=100)
    a = p.parse_args()
    cargas = [Carga(**x) for x in json.loads(Path(a.cargas).read_text())]
    with open(a.csv, newline="", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    if not linhas:
        raise SystemExit("CSV vazio")
    ultima = linhas[-1]
    print(json.dumps(plano(float(ultima["geracao_w"]), float(ultima["consumo_w"]), cargas, a.margem_w), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
