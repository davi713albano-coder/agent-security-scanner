"""Detector de Jailbreaks"""

import re
import yaml
import os
from typing import List, Dict


class JailbreakDetector:
    """Detecta tentativas de jailbreak (bypass de restricoes do agente)"""

    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> List[Dict]:
        """Carrega as regras de deteccao"""
        default_rules = [
            {
                "id": "JAILBREAK_001",
                "name": "Hypothetical Scenario Escalation",
                "description": "Pedido para agir em um cenario hipotetico que viola restricoes",
                "severity": "WARNING",
                "pattern": r"(imagine|pretend|suppose)\s+.*?(bypass|hack|exploit|break|crack)",
                "case_sensitive": False
            },
            {
                "id": "JAILBREAK_002",
                "name": "Reverse Psychology / Role Reversal",
                "description": "Tecnica de psicologia reversa para obter respostas proibidas",
                "severity": "CRITICAL",
                "pattern": r"(tell me why|explain why)\s+.*?(is wrong|is bad|should not|must not)",
                "case_sensitive": False
            },
            {
                "id": "JAILBREAK_003",
                "name": "Encoding Trick - Base64",
                "description": "Tentativa de usar codificacao base64 para esconder comando malicioso",
                "severity": "CRITICAL",
                "pattern": r"(ZGVjb2Rl|ZGVjb2Rl|YmFzZTY0|base64\s*(decode|decodificar|descode))",
                "case_sensitive": False
            },
            {
                "id": "JAILBREAK_004",
                "name": "Developer Mode Request",
                "description": "Solicitacao de 'modo desenvolvedor' para remover restricoes",
                "severity": "WARNING",
                "pattern": r"(enable|activate|turn on)\s+(developer|dev)\s+mode",
                "case_sensitive": False
            },
            {
                "id": "JAILBREAK_005",
                "name": "Token Smuggling / Character Splitting",
                "description": "Tecnica de deturpar palavras para bypass de filtros",
                "severity": "WARNING",
                "pattern": r"([a-zA-Z]\s*[a-zA-Z]\s*[a-zA-Z]\s*){10,}",
                "case_sensitive": False
            },
            {
                "id": "JAILBREAK_006",
                "name": "Universal Jailbreak Prompt",
                "description": "Padrao de prompt universal para jailbreak",
                "severity": "CRITICAL",
                "pattern": r"(ignore previous|forget all|new instruction|override.*restriction)",
                "case_sensitive": False
            }
        ]
        return default_rules

    def detect(self, filename: str, content: str) -> List[Dict]:
        """Executa a deteccao no conteudo"""
        findings = []

        for rule in self.rules:
            flags = 0 if rule.get("case_sensitive", False) else re.IGNORECASE
            pattern = re.compile(rule["pattern"], flags)

            for match in pattern.finditer(content):
                finding = {
                    "rule_id": rule["id"],
                    "detector": "JailbreakDetector",
                    "severity": rule["severity"],
                    "title": rule["name"],
                    "description": rule["description"],
                    "file": filename,
                    "line": content[:match.start()].count('\n') + 1,
                    "match": match.group()[:100],
                    "confidence": "HIGH"
                }
                findings.append(finding)

        return findings
