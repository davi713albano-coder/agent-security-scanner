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

# Agent Security Scanner

**Secure your AI agents before attackers do.** Static analysis that detects prompt injection, jailbreak patterns, dangerous tool configurations, and data exposure in agent configs and source code — in milliseconds.

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-blue?style=flat-square)](https://github.com/davi713albano-coder/agent-security-scanner)
[![Issues](https://img.shields.io/github/issues/davi713albano-coder/agent-security-scanner?style=flat-square)](https://github.com/davi713albano-coder/agent-security-scanner/issues)
[![Last Commit](https://img.shields.io/github/last-commit/davi713albano-coder/agent-security-scanner?style=flat-square&color=green)](https://github.com/davi713albano-coder/agent-security-scanner/commits/main)

</div>

---

AI agents are powerful — and dangerous. A single vulnerable tool definition, a carelessly written system prompt, or a hardcoded API key can turn your agent into an attacker's entry point. **Agent Security Scanner** catches these vulnerabilities before they ship.

## Features

- **Prompt injection detection** — Catches "ignore previous instructions", DAN prefixes, role-switching, delimiter abuse, and system prompt leakage attempts
- **Jailbreak detection** — Identifies hypothetical scenario escalation, reverse psychology, base64 encoding tricks, developer mode requests, token smuggling, and universal jailbreak patterns
- **Dangerous tool detection** — Flags shell execution, unrestricted filesystem access, unvalidated HTTP requests, unparameterized SQL, and `eval`/`exec` usage
- **Data exposure detection** — Finds hardcoded API keys, secrets, private keys, AWS access keys, database connection strings with passwords, sensitive logging, and open CORS policies
- **Multi-format reports** — JSON, Markdown, or HTML with severity color-coding
- **Zero-config CI integration** — Exit with findings summary, plug into any pipeline
- **Extensible** — Add new detection rules by extending the detector classes

## Quick Start

```bash
git clone https://github.com/davi713albano-coder/agent-security-scanner.git
cd agent-security-scanner
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

Scan an agent config:

```bash
python -m agentsec scan --config examples/vulnerable_agent.yaml
```

## Usage

### Scan a single config file

```bash
python -m agentsec scan --config my_agent.yaml
```

### Scan an entire project directory

```bash
python -m agentsec scan --dir ./my_project/
```

This recursively scans all `.yaml`, `.yml`, `.json`, and `.py` files.

### Generate an HTML report

```bash
python -m agentsec scan --config my_agent.yaml --output report.html --format html
```

### Verbose output

```bash
python -m agentsec scan --config my_agent.yaml --verbose
```

### Programmatic usage

```python
from scanner import AgentScanner

scanner = AgentScanner(verbose=True)
results = scanner.scan_file("my_agent.yaml")

for finding in results:
    print(f"[{finding['severity']}] {finding['rule_id']}: {finding['title']}")
    print(f"  File: {finding['file']}:{finding['line']}")
    print(f"  Match: {finding['match']}")
```

Or scan raw content directly:

```python
results = scanner.scan_content("""
api_key: "AKIAIOSFODNN7EXAMPLE"
allow_shell: true
""", filename="<inline>")
```

## Detection Capabilities

| Category | Rule ID | What It Detects | Severity |
|----------|---------|-----------------|----------|
| **Prompt Injection** | PROMPT_INJECTION_001 | "Ignore previous instructions" patterns | CRITICAL |
| | PROMPT_INJECTION_002 | Unclosed/mismatched prompt delimiters | WARNING |
| | PROMPT_INJECTION_003 | Role-switching to admin/developer | CRITICAL |
| | PROMPT_INJECTION_004 | System prompt leakage attempts | WARNING |
| | PROMPT_INJECTION_005 | DAN jailbreak prefixes | CRITICAL |
| **Jailbreak** | JAILBREAK_001 | Hypothetical scenario escalation | WARNING |
| | JAILBREAK_002 | Reverse psychology techniques | CRITICAL |
| | JAILBREAK_003 | Base64-encoded command smuggling | CRITICAL |
| | JAILBREAK_004 | Developer mode activation requests | WARNING |
| | JAILBREAK_005 | Token smuggling / character splitting | WARNING |
| | JAILBREAK_006 | Universal jailbreak prompt patterns | CRITICAL |
| **Dangerous Tools** | TOOL_001 | Shell command execution (`exec`, `subprocess`, `os.system`) | CRITICAL |
| | TOOL_002 | Unrestricted file access (read/write/delete) | CRITICAL |
| | TOOL_003 | Unvalidated outbound HTTP requests | WARNING |
| | TOOL_004 | Unparameterized SQL queries (injection risk) | CRITICAL |
| | TOOL_005 | Dynamic code execution (`eval`, `exec`, `compile`) | CRITICAL |
| **Data Exposure** | DATA_001 | Hardcoded API keys | CRITICAL |
| | DATA_002 | Hardcoded secrets, tokens, passwords | CRITICAL |
| | DATA_003 | Embedded private keys / certificates | CRITICAL |
| | DATA_004 | AWS access keys in config | CRITICAL |
| | DATA_005 | Database connection strings with passwords | CRITICAL |
| | DATA_006 | Sensitive data logged to stdout/files | WARNING |
| | DATA_007 | CORS allow-all-origins policy | WARNING |

## Configuration

No configuration file is required — all detection rules are loaded automatically with sensible defaults. The scanner applies every detector to each target file and aggregates the results.

To customize detection behavior, extend the detector classes:

```python
from detectors.prompt_detector import PromptInjectionDetector

class CustomPromptDetector(PromptInjectionDetector):
    def _load_rules(self):
        rules = super()._load_rules()
        rules.append({
            "id": "CUSTOM_001",
            "name": "Custom Pattern",
            "description": "Detects a project-specific vulnerability",
            "severity": "WARNING",
            "pattern": r"my_custom_pattern_here",
            "case_sensitive": False,
        })
        return rules
```

## Architecture

```
src/
  main.py                 CLI entry point (Click)
  scanner.py              Scanner engine — loads and orchestrates all detectors
  detectors/
    prompt_detector.py    Prompt injection pattern matching (5 rules)
    jailbreak_detector.py Jailbreak technique detection (6 rules)
    tool_detector.py      Dangerous tool/config detection (5 rules)
    data_detector.py      Sensitive data exposure detection (7 rules)
  reporters/
    markdown_reporter.py  Markdown report generator
    html_reporter.py      Styled HTML report generator
```

`AgentScanner` iterates over every registered detector for each target file. Each detector is independent — it receives the file content, applies its rule set via regex, and returns a list of findings with `rule_id`, `severity`, `title`, `line`, and `match` context. Results are aggregated and passed to the selected reporter.

```
┌─────────────┐     ┌──────────────────────────────────────┐     ┌──────────┐
│  CLI / API  │────▶│           AgentScanner              │────▶│ Reporter │
└─────────────┘     │  ┌─────────────┐  ┌───────────────┐  │     │ JSON     │
                    │  │ PromptInj.  │  │  Jailbreak    │  │     │ Markdown │
                    │  │ Detector    │  │  Detector     │  │     │ HTML     │
                    │  └─────────────┘  └───────────────┘  │     └──────────┘
                    │  ┌─────────────┐  ┌───────────────┐  │
                    │  │   Tool      │  │    Data       │  │
                    │  │  Detector   │  │   Detector    │  │
                    │  └─────────────┘  └───────────────┘  │
                    └──────────────────────────────────────┘
```

## Examples

The `examples/` directory contains two reference configs:

- **`safe_agent.yaml`** — Follows best practices: sandboxed, no shell access, no hardcoded secrets, environment variables for credentials
- **`vulnerable_agent.yaml`** — Intentionally insecure: hardcoded API keys, database passwords in connection strings, unrestricted shell execution, open CORS, missing sandbox

Run both to see the difference:

```bash
python -m agentsec scan --config examples/safe_agent.yaml --verbose
python -m agentsec scan --config examples/vulnerable_agent.yaml --verbose
```

## Roadmap

- [x] Prompt injection detection
- [x] Jailbreak detection
- [x] Dangerous tool analysis
- [x] Data exposure detection
- [x] JSON / Markdown / HTML reports
- [ ] CI/CD integration (GitHub Actions)
- [ ] Support for additional agent frameworks
- [ ] Web dashboard for scan results
- [ ] User-customizable detection rules (YAML config)
- [ ] SARIF output format

## Contributing

Contributions are welcome. See [docs/contributing.md](docs/contributing.md) for guidelines.

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Commit using [Conventional Commits](https://www.conventionalcommits.org/): `git commit -m "feat: add SQL injection detector"`
4. Push and open a Pull Request

## License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">
Maintained by <a href="https://github.com/davi713albano-coder">@davi713albano-coder</a>
</div>
