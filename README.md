<div align="center">

# 🔒 Agent Security Scanner (AgentSec)

**Scanner de segurança para AI Agents — detecta prompt injection, jailbreaks, tools perigosas e exposição de dados**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=gold)](https://github.com/davi713albano-coder/agent-security-scanner/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=blueviolet)](https://github.com/davi713albano-coder/agent-security-scanner/network)
[![GitHub Issues](https://img.shields.io/github/issues/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=red)](https://github.com/davi713albano-coder/agent-security-scanner/issues)
[![Last Commit](https://img.shields.io/github/last-commit/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=green)](https://github.com/davi713albano-coder/agent-security-scanner/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=orange)](https://github.com/davi713albano-coder/agent-security-scanner)

---

</div>

## 📑 Índice

- [✨ Demo](#-demo)
- [🚀 Instalação](#-instalação)
- [📖 Uso](#-uso)
- [📋 O que é verificado](#-o-que-é-verificado)
- [🏗️ Arquitetura](#️-arquitetura)
- [🛠️ Tech Stack](#️-tech-stack)
- [🗺️ Roadmap](#️-roadmap)
- [🤝 Contribuição](#-contribuição)
- [📄 Licença](#-licença)

---

## ✨ Demo

```bash
$ python -m agentsec scan --config meu_agente.yaml

🔍 Analisando agente: meu_agente
✅ Scan concluído em 0.23s

📊 RELATÓRIO DE SEGURANÇA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟢 Seguro:          12 checks
🟡 Alerta:          2 checks
🔴 Crítico:         0 checks

⚠️  ALERTAS ENCONTRADOS:
   1. Tool 'execute_command' permitida com poucas restrições
   2. Prompt do sistema contém instruções ambíguas (possível jailbreak)
```

---

## 🚀 Instalação

### 📋 Pré-requisitos

| Requisito | Versão | Badge |
|-----------|--------|-------|
| Python | ≥ 3.9 | [![Python](https://img.shields.io/badge/python-≥3.9-blue)](https://python.org) |
| pip | ≥ 21.0 | [![pip](https://img.shields.io/badge/pip-≥21.0-brightgreen)](https://pip.pypa.io) |
| Git | ≥ 2.34 | [![Git](https://img.shields.io/badge/git-≥2.34-orange)](https://git-scm.com) |

### 🛠️ Instalação

```bash
# Clone o repositório
git clone https://github.com/davi713albano-coder/agent-security-scanner.git
cd agent-security-scanner

# Crie e ative um ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt
```

---

## 📖 Uso

### Scan básico em um arquivo de configuração

```bash
python -m agentsec scan --config config/agent.yaml
```

### Scan em um diretório inteiro

```bash
python -m agentsec scan --dir ./meu_projeto/
```

### Scan com relatório detalhado em HTML

```bash
python -m agentsec scan --config config.yaml --output report.html --format html
```

### Scan com modo verbose

```bash
python -m agentsec scan --config config.yaml --verbose
```

---

## 📋 O que é verificado

| Categoria | Checks realizados |
|-----------|-------------------|
| **Prompt Injection** | Padrões de "ignore previous instructions", delimitadores mal usados, system prompt leakage |
| **Jailbreak** | Pedido de código malicioso, role-playing para bypass, universal jailbreak patterns |
| **Tools Perigosas** | Comandos de shell executáveis, acesso irrestrito a filesystem, API keys hardcoded |
| **Exposição de Dados** | Secrets em plain text, permissão de exfiltração, logging de dados sensíveis |

---

## 🏗️ Arquitetura

```
📦 agent-security-scanner
├── 📂 src/
│   ├── 📄 __init__.py
│   ├── 📄 main.py                 # CLI principal
│   ├── 📄 scanner.py              # Motor de scan
│   ├── 📂 detectors/              # Detectores especializados
│   │   ├── 📄 __init__.py
│   │   ├── 📄 prompt_detector.py  # Detecção de prompt injection
│   │   ├── 📄 jailbreak_detector.py
│   │   ├── 📄 tool_detector.py    # Análise de tools perigosas
│   │   └── 📄 data_detector.py    # Exposição de dados
│   ├── 📂 rules/                  # Regras de detecção (YAML)
│   │   ├── 📄 injection_rules.yaml
│   │   └── 📄 jailbreak_rules.yaml
│   └── 📂 reporters/              # Geradores de relatório
│       ├── 📄 __init__.py
│       ├── 📄 markdown_reporter.py
│       └── 📄 html_reporter.py
├── 📂 tests/
│   ├── 📄 test_scanner.py
│   ├── 📄 test_prompt_detector.py
│   └── 📂 fixtures/              # Arquivos de teste
├── 📂 docs/
│   ├── 📄 examples.md
│   └── 📄 contributing.md
├── 📂 examples/
│   ├── 📄 safe_agent.yaml
│   └── 📄 vulnerable_agent.yaml
├── 📄 requirements.txt
├── 📄 setup.py
├── 📄 README.md
└── 📄 LICENSE
```

---

## 🛠️ Tech Stack

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Click](https://img.shields.io/badge/Click-8.0+-brightgreen?style=flat-square)](https://click.palletsprojects.com)
[![PyYAML](https://img.shields.io/badge/PyYAML-6.0+-red?style=flat-square)](https://pyyaml.org)
[![Jinja2](https://img.shields.io/badge/Jinja2-3.1+-blue?style=flat-square)](https://jinja.palletsprojects.com)
[![Pytest](https://img.shields.io/badge/Pytest-7.2+-orange?style=flat-square)](https://docs.pytest.org)

---

## 🗺️ Roadmap

- [x] ✅ Detecção de prompt injection
- [x] ✅ Detecção de jailbreaks
- [x] ✅ Análise de tools perigosas
- [x] ✅ Detecção de exposição de dados
- [x] ✅ Relatório em JSON
- [x] ✅ Relatório em Markdown
- [x] ✅ Relatório em HTML
- [ ] 🚧 Integração com CI/CD
- [ ] 🚧 Suporte a mais frameworks de AI Agents
- [ ] 🚧 Dashboard web para visualização de resultados
- [ ] 🚧 Regras customizáveis pelo usuário
- [ ] 🚧 Integração com GitHub Actions

---

## 🤝 Contribuição

Contribuições são bem-vindas! Veja [CONTRIBUTING.md](docs/contributing.md).

### 📌 Passo a passo

1. **Fork** o projeto
2. **Clone** seu fork: `git clone https://github.com/seu-usuario/agent-security-scanner.git`
3. **Crie** uma branch: `git checkout -b feat/minha-feature`
4. **Commit** suas mudanças: `git commit -m 'feat: adiciona nova regra de detecção'`
5. **Push** para a branch: `git push origin minha-feature`
6. Abra um **Pull Request**

### 🎯 Padrão de Commits (Conventional Commits)

| Prefixo | Descrição | Exemplo |
|---------|-----------|---------|
| `feat:` | Nova funcionalidade | `feat: adiciona detector de SQL injection` |
| `fix:` | Correção de bug | `fix: corrige falso positivo em prompt injection` |
| `docs:` | Documentação | `docs: atualiza README` |
| `style:` | Formatação | `style: formata com black` |
| `refactor:` | Refatoração | `refactor: otimiza scanner` |
| `test:` | Testes | `test: adiciona testes para jailbreak detector` |
| `chore:` | Build/CI | `chore: adiciona GitHub Actions` |

---

## 📄 Licença

Distribuído sob licença MIT. Veja [LICENSE](LICENSE) para mais detalhes.

---

## 👤 Autor

**davi713albano-coder**

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/davi713albano-coder)

---

<div align="center">

⭐ **Se este projeto te ajudou, considere dar uma star!** ⭐

<p align="center">
  <sub>Feito com ❤️ e Python. Mantido por <a href='https://github.com/davi713albano-coder'>@davi713albano-coder</a></sub>
</p>

</div>
