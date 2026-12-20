from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Carga:
    nome: str
    potencia_w: float
    prioridade: int = 1
    min_excedente_w: float = 0

def plano(geracao_w: float, consumo_w: float, cargas: list[Carga], margem_w: float = 100) -> dict:
    campos = {"geracao_w": geracao_w, "consumo_w": consumo_w, "margem_w": margem_w}
    for campo, valor in campos.items():
        if not isfinite(valor) or valor < 0:
            raise ValueError(f"{campo} deve ser finito e não negativo")
    nomes = set()
    for carga in cargas:
        if not isinstance(carga.nome, str) or not carga.nome.strip() or carga.nome in nomes:
            raise ValueError("Cada carga deve ter um nome não vazio e único")
        nomes.add(carga.nome)
        if not isfinite(carga.potencia_w) or carga.potencia_w <= 0:
            raise ValueError(f"{carga.nome}: potencia_w deve ser finita e positiva")
        if not isfinite(carga.min_excedente_w) or carga.min_excedente_w < 0:
            raise ValueError(f"{carga.nome}: min_excedente_w deve ser finito e não negativo")
        if type(carga.prioridade) is not int or carga.prioridade < 1:
            raise ValueError(f"{carga.nome}: prioridade deve ser um inteiro positivo")

    excedente = geracao_w - consumo_w
    disponivel = max(0.0, excedente - margem_w)
    ligar, esperar = [], []
    ordenadas = sorted(cargas, key=lambda c: (c.prioridade, c.potencia_w))
    for indice, carga in enumerate(ordenadas):
        precisa = max(carga.potencia_w, carga.min_excedente_w)
        if disponivel >= precisa:
            ligar.append(carga.nome)
            disponivel -= carga.potencia_w
        else:
            # Prioridade estrita: não pula carga importante para ligar menor.
            esperar.extend(c.nome for c in ordenadas[indice:])
            break
    return {
        "modo": "dry-run",
        "geracao_w": geracao_w,
        "consumo_w": consumo_w,
        "excedente_w": excedente,
        "margem_w": margem_w,
        "ligar": ligar,
        "esperar": esperar,
        "sobra_apos_plano_w": disponivel,
    }
