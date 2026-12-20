import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from solar_br.core import Carga, plano


class PlanoTest(unittest.TestCase):
    def test_liga_por_prioridade_com_margem(self):
        r = plano(3200, 900, [Carga("a", 750, 1), Carga("b", 1500, 2), Carga("c", 250, 3)], margem_w=0)
        self.assertEqual(r["ligar"], ["a", "b"])
        self.assertEqual(r["esperar"], ["c"])

    def test_sem_excedente_nao_liga(self):
        self.assertEqual(plano(500, 900, [Carga("a", 100, 1)])["ligar"], [])

    def test_nao_pula_carga_que_nao_cabe(self):
        r = plano(3200, 900, [Carga("a", 750, 1), Carga("b", 1500, 2), Carga("c", 250, 3)])
        self.assertEqual(r["ligar"], ["a"])
        self.assertEqual(r["esperar"], ["b", "c"])

    def test_rejeita_entradas_invalidas(self):
        for geracao, carga, margem in (
            (float("nan"), Carga("a", 100), 100),
            (150, Carga("a", -100), 100),
            (150, Carga("a", 100), -100),
        ):
            with self.subTest(geracao=geracao, carga=carga, margem=margem):
                with self.assertRaises(ValueError):
                    plano(geracao, 50, [carga], margem)


class CliTest(unittest.TestCase):
    def rodar(self, arquivo):
        return subprocess.run(
            [sys.executable, "-m", "solar_br.cli", str(arquivo), "--cargas", "examples/cargas.json"],
            cwd=RAIZ, env={**os.environ, "PYTHONPATH": "src"}, capture_output=True, text=True,
        )

    def test_exemplo_publico(self):
        r = self.rodar("examples/leitura.csv")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), {
            "modo": "dry-run", "geracao_w": 3200, "consumo_w": 900, "excedente_w": 2300,
            "margem_w": 100, "ligar": ["bomba_piscina"],
            "esperar": ["aquecedor_agua", "carregador_bicicleta"], "sobra_apos_plano_w": 1450,
        })

    def test_le_ultima_linha_inclusive_com_bom(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "leituras.csv"
            caminho.write_text("geracao_w,consumo_w\n500,900\n3200,900\n", encoding="utf-8-sig")
            r = self.rodar(caminho)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(json.loads(r.stdout)["geracao_w"], 3200)

    def test_falha_sem_plano_quando_csv_invalido(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "leituras.csv"
            for entrada in ("geracao_w\n200\n", "geracao_w,consumo_w\nnan,0\n", "geracao_w,consumo_w\n"):
                with self.subTest(entrada=entrada):
                    caminho.write_text(entrada, encoding="utf-8")
                    r = self.rodar(caminho)
                    self.assertEqual(r.returncode, 2)
                    self.assertEqual(r.stdout, "")
                    self.assertNotIn("Traceback", r.stderr)
