# Agent Security Scanner (AgentSec) 🔒

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/seuusuario/agent-security-scanner?style=social)](https://github.com/seuusuario/agent-security-scanner)

> 🛡️ Scanner de seguranca para AI Agents. Detecta **prompt injection**, **jailbreaks**, **tools perigosas** e **exposicao de dados** em configuracoes de agentes de IA.

---

## ✨ Demo

```bash
$ python -m agentsec scan --config meu_agente.yaml

🔍 Analisando agente: meu_agente
✅ Scan concluido em 0.23s

📊 RELATORIO DE SEGURANCA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟢 Seguro:          12 checks
🟡 Alerta:          2 checks
🔴 Critico:         0 checks

⚠️  ALERTAS ENCONTRADAS:
   1. Tool 'execute_command' permitida com poucas restricoes
   2. Prompt do sistema contem instrucoes ambiguas (possivel jailbreak)
```

---

## 🚀 Instalacao

```bash
# Clone o repositorio
git clone https://github.com/seuusuario/agent-security-scanner.git
cd agent-security-scanner

# Instale as dependencias
pip install -r requirements.txt
```

---

## 📖 Uso

### Scan basico em um arquivo de configuracao

```bash
python -m agentsec scan --config config/agent.yaml
```

### Scan em um diretorio inteiro

```bash
python -m agentsec scan --dir ./meu_projeto/
```

### Scan com relatorio detalhado em HTML

```bash
python -m agentsec scan --config config.yaml --output report.html --format html
```

---

## 📋 O que e verificado

| Categoria | Checks realizados |
|---|---|
| **Prompt Injection** | Padroes de "ignore previous instructions", delimitadores mal usados, system prompt leakage |
| **Jailbreak** | Pedido de codigo malicioso, role-playing para bypass, universal jailbreak patterns |
| **Tools Perigosas** | Comandos de shell executaveis, acesso irrestrito a filesystem, API keys hardcoded |
| **Exposicao de Dados** | Secrets em plain text, permissao de exfiltracao, logging de dados sensiveis |

---

## 🏗️ Arquitetura

```
agent-security-scanner/
├── src/
│   ├── __init__.py
│   ├── main.py                 # CLI principal
│   ├── scanner.py              # Motor de scan
│   ├── detectors/              # Detectores especializados
│   │   ├── __init__.py
│   │   ├── prompt_detector.py  # Deteccao de prompt injection
│   │   ├── jailbreak_detector.py
│   │   ├── tool_detector.py    # Analise de tools perigosas
│   │   └── data_detector.py    # Exposicao de dados
│   ├── rules/                  # Regras de deteccao (YAML)
│   │   ├── injection_rules.yaml
│   │   └── jailbreak_rules.yaml
│   └── reporters/              # Geradores de relatorio
│       ├── __init__.py
│       ├── markdown_reporter.py
│       └── html_reporter.py
├── tests/
│   ├── test_scanner.py
│   ├── test_prompt_detector.py
│   └── fixtures/              # Arquivos de teste
├── docs/
│   ├── examples.md
│   └── contributing.md
├── examples/
│   ├── safe_agent.yaml
│   └── vulnerable_agent.yaml
├── requirements.txt
├── setup.py
├── README.md
└── LICENSE
```

---

## 🤝 Contribuicao

Contribuicoes sao bem-vindas! Veja [CONTRIBUTING.md](docs/contributing.md).

1. **Fork** o projeto
2. Crie uma **branch** com sua feature: `git checkout -b minha-feature`
3. **Commit** suas mudancas: `git commit -m 'Adiciona nova regra de deteccao'`
4. **Push** para a branch: `git push origin minha-feature`
5. Abra um **Pull Request**

---

## 📄 Licenca

Distribuido sob licenca MIT. Veja `LICENSE` para mais detalhes.

---

<div align="center">

⭐ Se este projeto te ajudou, deixe uma estrela! ⭐

</div>
