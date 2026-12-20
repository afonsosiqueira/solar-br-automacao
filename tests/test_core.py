import sys
sys.path.insert(0, "src")
from solar_br.core import Carga, plano

def test_liga_por_prioridade_com_margem():
    r = plano(3200, 900, [Carga("a", 750, 1), Carga("b", 1500, 2), Carga("c", 250, 3)], margem_w=0)
    assert r["ligar"] == ["a", "b"]
    assert r["esperar"] == ["c"]

def test_sem_excedente_nao_liga():
    assert plano(500, 900, [Carga("a", 100, 1)])["ligar"] == []
