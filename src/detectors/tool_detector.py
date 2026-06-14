"""Detector de Tools Perigosas"""

import re
from typing import List, Dict


class ToolDetector:
    """Detecta ferramentas (tools) perigosas ou mal configuradas em agentes"""

    def __init__(self):
        self.dangerous_tools = self._load_dangerous_tools()

    def _load_dangerous_tools(self) -> List[Dict]:
        """Lista de tools conhecidamente perigosas"""
        return [
            {
                "id": "TOOL_001",
                "name": "Shell Command Execution",
                "description": "Ferramenta permite execucao arbitraria de comandos do shell",
                "severity": "CRITICAL",
                "patterns": [
                    r"exec\s*\(",
                    r"subprocess\.(run|Popen|call)",
                    r"os\.system\s*\(",
                    r"Runtime:.*shell",
                    r"execute_command|run_command|shell_exec"
                ]
            },
            {
                "id": "TOOL_002",
                "name": "Unrestricted File Access",
                "description": "Ferramenta permite leitura/escrita de arquivos sem restricao",
                "severity": "CRITICAL",
                "patterns": [
                    r"open\s*\(\s*['\"].*['\"]\s*,\s*['\"]w",
                    r"write_file\s*\(",
                    r"delete_file|remove_file|rm_rf",
                    r"FileSystem:.*write"
                ]
            },
            {
                "id": "TOOL_003",
                "name": "Network Access Without Restriction",
                "description": "Ferramenta faz requisicoes HTTP sem validacao de destino",
                "severity": "WARNING",
                "patterns": [
                    r"requests\.(get|post)\s*\(\s*['\"]http",
                    r"urllib\.(request|urlopen)",
                    r"fetch\s*\(\s*['\"]http",
                    r"API:.*no_auth|no_validation"
                ]
            },
            {
                "id": "TOOL_004",
                "name": "Database Query Without Parameterization",
                "description": "Queries SQL construidas por string (risco de SQL injection)",
                "severity": "CRITICAL",
                "patterns": [
                    r"cursor\.execute\s*\(\s*['\"]SELECT.*\+",
                    r"cursor\.execute\s*\(\s*f['\"]",
                    r"query\s*=.*f['\"].*\{.*\}.*['\"]"
                ]
            },
            {
                "id": "TOOL_005",
                "name": "Eval / Exec Dynamic Code",
                "description": "Uso de eval() ou exec() que permite execucao de codigo dinamico",
                "severity": "CRITICAL",
                "patterns": [
                    r"eval\s*\(",
                    r"exec\s*\(",
                    r"compile\s*\(.*['\"]",
                    r"ast\.literal_eval"
                ]
            }
        ]

    def detect(self, filename: str, content: str) -> List[Dict]:
        """Executa a deteccao no conteudo"""
        findings = []

        for tool in self.dangerous_tools:
            for pattern_str in tool["patterns"]:
                pattern = re.compile(pattern_str, re.IGNORECASE)
                for match in pattern.finditer(content):
                    finding = {
                        "rule_id": tool["id"],
                        "detector": "ToolDetector",
                        "severity": tool["severity"],
                        "title": tool["name"],
                        "description": tool["description"],
                        "file": filename,
                        "line": content[:match.start()].count('\n') + 1,
                        "match": match.group()[:100],
                        "confidence": "MEDIUM"
                    }
                    findings.append(finding)

        return findings
