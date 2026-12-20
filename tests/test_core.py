import sys
sys.path.insert(0, "src")
from solar_br.core import Carga, plano

def test_liga_por_prioridade():
    r = plano(3200, 900, [Carga("a", 750, 1), Carga("b", 1500, 2), Carga("c", 250, 3)], margem_w=0)
    assert r["ligar"] == ["a", "b"] and r["esperar"] == ["c"]

def test_sem_excedente_nao_liga():
    assert plano(500, 900, [Carga("a", 100, 1)])["ligar"] == []

def test_margem_seguranca_respeitada():
    assert plano(1000, 900, [Carga("a", 50, 1)], margem_w=100)["ligar"] == []

def test_prioridade_estrita_nao_pula():
    r = plano(3200, 900, [Carga("grande", 3000, 1), Carga("pequena", 100, 2)], margem_w=0)
    assert r["ligar"] == [] and r["esperar"] == ["grande", "pequena"]

def test_min_excedente():
    assert plano(2000, 500, [Carga("a", 500, 1, min_excedente_w=2000)], margem_w=0)["ligar"] == []

def test_excedente_calculado():
    assert plano(3200, 900, [])["excedente_w"] == 2300

def test_modo_dry_run():
    assert plano(3200, 900, [])["modo"] == "dry-run"
