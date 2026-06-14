# Exemplos de uso do AgentSec

## Exemplo 1: Scan basico em um agente

```bash
# Clone o repositorio
git clone https://github.com/seuusuario/agent-security-scanner.git
cd agent-security-scanner

# Instale as dependencias
pip install -r requirements.txt

# Escaneie um arquivo de configuracao do seu agente
python -m agentsec scan --config meu_agente.yaml
```

## Exemplo 2: Scan com relatorio HTML

```bash
python -m agentsec scan --config meu_agente.yaml --output relatorio.html --format html
```

## Exemplo 3: Scan em um diretorio inteiro

```bash
python -m agentsec scan --dir ./meu_projeto/ --output scan_resultado.json --format json
```

## Exemplo 4: Scan em modo verbose

```bash
python -m agentsec scan --config meu_agente.yaml --verbose
```

## Exemplo 5: CI/CD Pipeline

```yaml
# github/workflows/security-scan.yaml
name: Security Scan

on: [push, pull_request]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run AgentSec
        run: |
          pip install -r requirements.txt
          python -m agentsec scan --dir . --output scan_report.html --format html
      - name: Upload report
        uses: actions/upload-artifact@v3
        with:
          name: security-report
          path: scan_report.html
```
