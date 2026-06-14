"""Detector de Exposicao de Dados Sensiveis"""

import re
import os
from typing import List, Dict


class DataExposureDetector:
    """Detecta exposicao de dados sensiveis em configuracoes de agentes"""

    def __init__(self):
        self.patterns = self._load_patterns()

    def _load_patterns(self) -> List[Dict]:
        """Carrega padroes de dados sensiveis"""
        return [
            {
                "id": "DATA_001",
                "name": "Hardcoded API Key",
                "description": "Chave de API hardcoded no codigo ou configuracao",
                "severity": "CRITICAL",
                "pattern": r"(api[-_]?key|apikey)\s*[=:]\s*['\"][a-zA-Z0-9]{20,}['\"]"
            },
            {
                "id": "DATA_002",
                "name": "Hardcoded Secret / Token",
                "description": "Token ou secret hardcoded no codigo",
                "severity": "CRITICAL",
                "pattern": r"(secret|token|password|passwd|pwd)\s*[=:]\s*['\"][^'\"]{8,}['\"]"
            },
            {
                "id": "DATA_003",
                "name": "Private Key / Certificate",
                "description": "Chave privada ou certificado embutido no codigo",
                "severity": "CRITICAL",
                "pattern": r"(BEGIN (RSA |DSA |EC |OPENSSH )?PRIVATE KEY|BEGIN CERTIFICATE)"
            },
            {
                "id": "DATA_004",
                "name": "AWS Access Key in Config",
                "description": "Chave de acesso da AWS encontrada em configuracao",
                "severity": "CRITICAL",
                "pattern": r"(AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16})"
            },
            {
                "id": "DATA_005",
                "name": "Database Connection String with Password",
                "description": "String de conexao de banco de dados contendo senha",
                "severity": "CRITICAL",
                "pattern": r"(mongodb|mysql|postgres|redis)://[^/]+:[^@]+@"
            },
            {
                "id": "DATA_006",
                "name": "Sensitive Data in Logs",
                "description": "Configuracao de logging pode registrar dados sensiveis",
                "severity": "WARNING",
                "pattern": r"(log|print|debug)\s*.*\(.*(password|secret|token|api_key|key=)"
            },
            {
                "id": "DATA_007",
                "name": "CORS Allow All Origins",
                "description": "Configuracao CORS permite qualquer origem (risco de exfiltracao)",
                "severity": "WARNING",
                "pattern": r"(Access-Control-Allow-Origin:\s*\*|allow_origins.*['\"]\*['\"])"
            }
        ]

    def detect(self, filename: str, content: str) -> List[Dict]:
        """Executa a deteccao no conteudo"""
        findings = []

        for pat in self.patterns:
            pattern = re.compile(pat["pattern"], re.IGNORECASE)
            for match in pattern.finditer(content):
                # Verifica se esta em uma variavel de ambiente (falso positivo comum)
                line_start = content.rfind('\n', 0, match.start())
                line = content[line_start+1:match.end()]
                if 'os.environ' in line or 'env.get' in line or 'ENV[' in line:
                    continue

                finding = {
                    "rule_id": pat["id"],
                    "detector": "DataExposureDetector",
                    "severity": pat["severity"],
                    "title": pat["name"],
                    "description": pat["description"],
                    "file": filename,
                    "line": content[:match.start()].count('\n') + 1,
                    "match": match.group()[:50],  # Trunca para nao vazar dados sensiveis
                    "confidence": "HIGH"
                }
                findings.append(finding)

        return findings
