# Solar BR Automação

Simulador em português para planejar quais cargas cabem no excedente instantâneo de energia solar. A CLI lê arquivos locais e imprime um plano em JSON. **Ela não aciona dispositivos, não controla o inversor e não altera proteções elétricas.**

## Teste com os arquivos de exemplo

Você só precisa de Python 3.9 ou superior. Rode na raiz do repositório:

```bash
PYTHONPATH=src python3 -m solar_br.cli examples/leitura.csv --cargas examples/cargas.json
```

No PowerShell:

```powershell
$env:PYTHONPATH = 'src'
python -m solar_br.cli examples/leitura.csv --cargas examples/cargas.json
```

A última leitura do CSV tem 3.200 W de geração e 900 W de consumo. Com 100 W de reserva, o simulador dispõe de 2.200 W para planejar as cargas. A bomba de 750 W cabe. O aquecedor não cabe nos 1.450 W restantes, e a bicicleta espera porque o simulador não pula cargas de maior prioridade.

```json
{
  "modo": "dry-run",
  "geracao_w": 3200.0,
  "consumo_w": 900.0,
  "excedente_w": 2300.0,
  "margem_w": 100,
  "ligar": ["bomba_piscina"],
  "esperar": ["aquecedor_agua", "carregador_bicicleta"],
  "sobra_apos_plano_w": 1450.0
}
```

## Use seus dados

- **CSV:** colunas `geracao_w` e `consumo_w` em watts, separadas por vírgula. Use ponto decimal. O cálculo usa a última linha na ordem do arquivo; `timestamp` e `bateria_pct` não entram no cálculo.
- **JSON:** veja [a lista de cargas de exemplo](examples/cargas.json). Cada carga precisa de `nome` único e `potencia_w` positiva. A prioridade padrão é 1 (menor número vem primeiro); a carga de menor potência desempata. O campo `min_excedente_w` define o mínimo disponível para iniciar a carga.
- **Reserva:** use `--margem-w 150` para reservar 150 W em vez dos 100 W padrão.

## Integrações e limites

- [Home Assistant](home-assistant/automacao-excedente.yaml): exemplo separado que notifica a partir de um sensor já configurado; não aciona cargas nem lê o JSON da CLI.
- [ESPHome](esphome/esp32-sensor-exemplo.yaml): rascunho de leitura ADC bruta e não calibrada, não mede watts e não foi testado em hardware.
- A CLI não implementa histerese, tempo mínimo ligado, desligamento, cálculo de economia ou importadores por marca. Não use a simulação como proteção elétrica.

Contribuições são bem-vindas. Veja [como contribuir](CONTRIBUTING.md). Licença [MIT](LICENSE).
