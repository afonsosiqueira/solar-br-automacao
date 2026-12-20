from dataclasses import dataclass

@dataclass(frozen=True)
class Carga:
    nome: str
    potencia_w: float
    prioridade: int = 1
    min_excedente_w: float = 0

def plano(geracao_w: float, consumo_w: float, cargas: list[Carga], margem_w: float = 100) -> dict:
    excedente = geracao_w - consumo_w
    disponivel = max(0.0, excedente - margem_w)
    ligar, esperar = [], []
    for carga in sorted(cargas, key=lambda c: (c.prioridade, c.potencia_w)):
        precisa = max(carga.potencia_w, carga.min_excedente_w)
        if disponivel >= precisa:
            ligar.append(carga.nome)
            disponivel -= carga.potencia_w
        else:
            esperar.append(carga.nome)
            # Prioridade estrita: não pula carga importante para ligar menor.
            esperar.extend(c.nome for c in sorted(cargas, key=lambda c: (c.prioridade, c.potencia_w)) if c.nome not in ligar and c.nome not in esperar)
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
