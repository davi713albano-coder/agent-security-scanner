"""Gerador de relatorio Markdown"""

from typing import List, Dict


class MarkdownReporter:
    """Gera relatorios em formato Markdown"""

    def generate(self, results: List[Dict]) -> str:
        if not results:
            return "# AgentSec - Relatorio de Seguranca\n\n✅ Nenhuma vulnerabilidade detectada!\n"

        lines = [
            "# AgentSec - Relatorio de Seguranca\n",
            f"**Total de findings:** {len(results)}\n",
            "## Resultados\n"
        ]

        # Agrupa por severidade
        severities = {"CRITICAL": [], "WARNING": [], "INFO": []}
        for r in results:
            sev = r.get("severity", "INFO")
            if sev not in severities:
                sev = "INFO"
            severities[sev].append(r)

        for severity, items in severities.items():
            if not items:
                continue
            icon = "🔴" if severity == "CRITICAL" else "🟡" if severity == "WARNING" else "🟢"
            lines.append(f"\n### {icon} {severity} ({len(items)})\n")
            for item in items:
                lines.append(f"**{item['title']}** (`{item['rule_id']}`)")
                lines.append(f"- **Severidade:** {item['severity']}")
                lines.append(f"- **Arquivo:** {item['file']}:{item['line']}")
                lines.append(f"- **Descricao:** {item['description']}")
                lines.append(f"- **Match:** `{item['match']}`")
                lines.append(f"- **Confianca:** {item['confidence']}")
                lines.append("")

        return "\n".join(lines)
