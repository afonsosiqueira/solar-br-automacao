# Solar BR Automação

Automação open source, em português, para usar excedente de placas solares em casa no Brasil: ligar cargas flexíveis quando sobra energia, desligar quando falta, registrar economia e alertar queda de geração.

> Segurança: modo padrão é simulação (`dry-run`). Não conecte relés em rede elétrica sem profissional habilitado, disjuntor adequado e isolamento. Este projeto não controla inversor nem altera proteção elétrica.

## O que faz
- Lê CSV exportado de inversor/app: `timestamp,geracao_w,consumo_w,bateria_pct`
- Calcula excedente: geração - consumo
- Decide cargas por prioridade, potência, tempo mínimo ligado e histerese
- Gera plano JSON auditável antes de qualquer acionamento
- Exemplos Home Assistant e ESPHome para sensor/relé de baixa potência

## Uso rápido
```bash
python3 -m solar_br.cli examples/leitura.csv --cargas examples/cargas.json
PYTHONPATH=src python3 -m solar_br.cli examples/leitura.csv --cargas examples/cargas.json
```

## Roadmap
- Importadores Growatt, Deye, Huawei, Solis, Fronius via CSV/API pública documentada
- Previsão simples por histórico + irradiância
- Tarifa branca, bandeira tarifária e custo evitado R$/kWh
- Dashboard local sem nuvem

Licença MIT.
