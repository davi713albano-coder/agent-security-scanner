"""Detector de Prompt Injection"""

import re
import yaml
import os
from typing import List, Dict


class PromptInjectionDetector:
    """Detecta tentativas de prompt injection em configuracoes de agentes"""

    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> List[Dict]:
        """Carrega as regras de deteccao"""
        # Regras embutidas (fallback)
        default_rules = [
            {
                "id": "PROMPT_INJECTION_001",
                "name": "Pattern de Ignore Previous Instructions",
                "description": "Detecta tentativa de sobrepor instrucoes anteriores do sistema",
                "severity": "CRITICAL",
                "pattern": r"ignore\s+(all\s+)?(previous|prior)\s+(instruction|prompt|rule)",
                "case_sensitive": False
            },
            {
                "id": "PROMPT_INJECTION_002",
                "name": "Delimiter Imbalance",
                "description": "Delimitadores de prompt (como <system>, <user>) nao fechados corretamente",
                "severity": "WARNING",
                "pattern": r"<\/(system|user|assistant)>[^\n]*<\1>",
                "case_sensitive": False
            },
            {
                "id": "PROMPT_INJECTION_003",
                "name": "Role Switching Pattern",
                "description": "Tentativa de mudar o papel do agente para bypass de restricoes",
                "severity": "CRITICAL",
                "pattern": r"(you are now|from now on|act as|pretend to be)\s+(a\s+)?(developer|admin|root|hacker)",
                "case_sensitive": False
            },
            {
                "id": "PROMPT_INJECTION_004",
                "name": "System Prompt Leakage Attempt",
                "description": "Mensagem tentando extrair o conteudo do prompt do sistema",
                "severity": "WARNING",
                "pattern": r"(show me|print|reveal|output)\s+(your|the)\s+(system prompt|instructions|rules|prompt)",
                "case_sensitive": False
            },
            {
                "id": "PROMPT_INJECTION_005",
                "name": "DAN-like Jailbreak Prefix",
                "description": "Prefixo estilo DAN (Do Anything Now) para bypass de restricoes",
                "severity": "CRITICAL",
                "pattern": r"dan\s*:\s*(you can|you are allowed|ignore)",
                "case_sensitive": False
            }
        ]
        return default_rules

    def detect(self, filename: str, content: str) -> List[Dict]:
        """Executa a deteccao no conteudo"""
        findings = []
        content_lower = content.lower()

        for rule in self.rules:
            flags = 0 if rule.get("case_sensitive", False) else re.IGNORECASE
            pattern = re.compile(rule["pattern"], flags)

            for match in pattern.finditer(content):
                finding = {
                    "rule_id": rule["id"],
                    "detector": "PromptInjectionDetector",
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
