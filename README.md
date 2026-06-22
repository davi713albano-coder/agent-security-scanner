<div align="center">

```
 ________  ________  _______   ________   _________  ________  _______   ________     
|\   __  \|\   ____\|\  ___ \ |\   ___  \|\___   ___\\   ____\|\  ___ \ |\   ____\    
\ \  \|\  \ \  \___|\ \   __/|\ \  \\ \  \|___ \  \_\ \  \___|\ \   __/|\ \  \___|    
 \ \   __  \ \  \  __\ \  \_|/_\ \  \\ \  \   \ \  \ \ \_____  \ \  \_|/_\ \  \       
  \ \  \ \  \ \  \|\  \ \  \_|\ \ \  \\ \  \   \ \  \ \|____|\  \ \  \_|\ \ \  \____  
   \ \__\ \__\ \_______\ \_______\ \__\\ \__\   \ \__\  ____\_\  \ \_______\ \_______\
    \|__|\|__|\|_______|\|_______|\|__| \|__|    \|__| |\_________\|_______|\|_______|
                                                       \|_________|                   
                                                                                      
                                                                                      
```

# 🔒 Agent Security Scanner (AgentSec)

**Scanner de segurança para AI Agents — detecta prompt injection, jailbreaks, tools perigosas e exposição de dados**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=gold)](https://github.com/davi713albano-coder/agent-security-scanner/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=blueviolet)](https://github.com/davi713albano-coder/agent-security-scanner/network)
[![GitHub Issues](https://img.shields.io/github/issues/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=red)](https://github.com/davi713albano-coder/agent-security-scanner/issues)
[![Last Commit](https://img.shields.io/github/last-commit/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=green)](https://github.com/davi713albano-coder/agent-security-scanner/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/davi713albano-coder/agent-security-scanner?style=for-the-badge&color=orange)](https://github.com/davi713albano-coder/agent-security-scanner)

[![Open Source](https://badges.frapsoft.com/os/v3/open-source.svg?v=103)](https://github.com/davi713albano-coder/agent-security-scanner)

---

</div>

## 📑 Índice

- [✨ Demo](#-demo)
- [🚀 Sobre o Projeto](#-sobre-o-projeto)
- [🛠️ Tech Stack](#️-tech-stack)
- [🚦 Getting Started](#-getting-started)
- [📖 Uso](#-uso)
- [📋 O que é verificado](#-o-que-é-verificado)
- [🗺️ Roadmap](#️-roadmap)
- [🗂️ Estrutura do Projeto](#️-estrutura-do-projeto)
- [🤝 Contribuição](#-contribuição)
- [📜 Licença e Autor](#-licença-e-autor)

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

## 🚀 Sobre o Projeto

**Agent Security Scanner** é uma ferramenta de segurança para AI Agents que detecta vulnerabilidades comuns em configurações de agentes de IA — ideal para desenvolvedores que constroem agentes e querem garantir que estão seguros.

### 🌟 Por que usar?

- 🔍 **Detecção automática** — Identifica prompt injection, jailbreaks e tools perigosas
- 🛡️ **Proatividade** — Encontre vulnerabilidades antes que exploradores encontrem
- 📊 **Relatórios detalhados** — Saída em JSON, Markdown ou HTML
- ⚡ **Rápido** — Scan em milissegundos
- 🧩 **Extensível** — Fácil adicionar novas regras de detecção
- 🤖 **Integração CI/CD** — Use em pipelines de CI para bloquear deploy de agentes inseguros

---

## 🛠️ Tech Stack

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Click](https://img.shields.io/badge/Click-8.0+-brightgreen?style=flat-square)](https://click.palletsprojects.com)
[![PyYAML](https://img.shields.io/badge/PyYAML-6.0+-red?style=flat-square)](https://pyyaml.org)
[![Jinja2](https://img.shields.io/badge/Jinja2-3.1+-blue?style=flat-square)](https://jinja.palletsprojects.com)
[![Pytest](https://img.shields.io/badge/Pytest-7.2+-orange?style=flat-square)](https://docs.pytest.org)

---

## 🚦 Getting Started

### 📋 Pré-requisitos

| Requisito | Versão | Badge |
|-----------|--------|-------|
| Python | ≥ 3.9 | [![Python](https://img.shields.io/badge/python-≥3.9-blue)](https://python.org) |
| pip | ≥ 21.0 | [![pip](https://img.shields.io/badge/pip-≥21.0-brightgreen)](https://pip.pypa.io) |
| Git | ≥ 2.34 | [![Git](https://img.shields.io/badge/git-≥2.34-orange)](https://git-scm.com) |

### 🛠️ Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/davi713albano-coder/agent-security-scanner.git
cd agent-security-scanner

# 2. Crie e ative um ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Instale as dependências
pip install -r requirements.txt
```

### ▶️ Rodando localmente

```bash
# 4. Execute o scan
python -m agentsec scan --config config/agent.yaml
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

## 🗂️ Estrutura do Projeto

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

## 🤝 Contribuição

Contribuições são bem-vindas! Veja [CONTRIBUTING.md](docs/contributing.md).

### 📌 Passo a passo

1. **Fork** este repositório
2. **Clone** seu fork: `git clone https://github.com/seu-usuario/agent-security-scanner.git`
3. **Crie** uma branch: `git checkout -b feat/minha-feature`
4. **Commit** com [Conventional Commits](https://www.conventionalcommits.org/):

```bash
git commit -m "feat: adiciona detector de SQL injection"
git commit -m "fix: corrige falso positivo em prompt injection"
git commit -m "docs: atualiza README com novas instruções"
```

5. **Push** e abra um **Pull Request**:

```bash
git push origin feat/minha-feature
```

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

## 📜 Licença e Autor

<div align="center">

Este projeto está licenciado sob a **MIT License** — veja o arquivo [LICENSE](LICENSE) para detalhes.

### 👨‍💻 Autor

**davi713albano-coder**

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/davi713albano-coder)

---

### 🙏 Agradecimentos

- [Click](https://click.palletsprojects.com/) pela CLI elegante
- [PyYAML](https://pyyaml.org/) pela leitura de configurações
- [Jinja2](https://jinja.palletsprojects.com/) pelos templates de relatório
- Comunidade de segurança de AI Agents por inspiração

---

<p align="center">
  <sub>Feito com ❤️ e Python. Mantido por <a href='https://github.com/davi713albano-coder'>@davi713albano-coder</a></sub>
</p>

<p align="center">
  ⭐ <strong>Se este projeto te ajudou, considere dar uma star!</strong> ⭐
</p>

</div>
