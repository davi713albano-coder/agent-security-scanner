"""Gerador de relatorio HTML"""

from typing import List, Dict


class HTMLReporter:
    """Gera relatorios em formato HTML"""

    def generate(self, results: List[Dict]) -> str:
        num_critical = sum(1 for r in results if r.get("severity") == "CRITICAL")
        num_warning = sum(1 for r in results if r.get("severity") == "WARNING")

        findings_html = ""
        for r in results:
            severity = r.get("severity", "INFO")
            color = "#ff4d4d" if severity == "CRITICAL" else "#ffcc00" if severity == "WARNING" else "#00cc66"
            findings_html += f"""
            <div style="border: 1px solid #ddd; border-left: 5px solid {color}; margin: 10px 0; padding: 15px; border-radius: 5px;">
                <h4>{r['title']} <code style="background:#333;color:#fff;padding:2px 6px;border-radius:3px;">{r['rule_id']}</code></h4>
                <p><strong>Severidade:</strong> <span style="color:{color}">{severity}</span></p>
                <p><strong>Arquivo:</strong> {r['file']}:{r['line']}</p>
                <p><strong>Descricao:</strong> {r['description']}</p>
                <p><strong>Match:</strong> <code>{r['match']}</code></p>
                <p><strong>Confianca:</strong> {r['confidence']}</p>
            </div>
            """

        html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>AgentSec - Relatorio de Seguranca</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; background: #111; color: #eee; }}
        h1 {{ color: #4CAF50; }}
        .summary {{ display: flex; gap: 20px; margin: 20px 0; }}
        .summary-box {{ border-radius: 8px; padding: 20px; text-align: center; flex: 1; }}
        .critical {{ background: #3a1a1a; color: #ff4d4d; }}
        .warning {{ background: #3a361a; color: #ffcc00; }}
        .safe {{ background: #1a3a2a; color: #00cc66; }}
        code {{ background: #333; padding: 2px 6px; border-radius: 3px; font-family: 'Courier New', monospace; }}
    </style>
</head>
<body>
    <h1>🛡️ AgentSec - Relatorio de Seguranca</h1>
    <div class="summary">
        <div class="summary-box critical">
            <h2>{num_critical}</h2>
            <p>CRITICO</p>
        </div>
        <div class="summary-box warning">
            <h2>{num_warning}</h2>
            <p>ALERTA</p>
        </div>
        <div class="summary-box safe">
            <h2>{len(results) - num_critical - num_warning}</h2>
            <p>INFO</p>
        </div>
    </div>
    <h2>Findings</h2>
    {findings_html if findings_html else '<p>✅ Nenhuma vulnerabilidade detectada!</p>'}
    <footer style="margin-top: 50px; text-align: center; color: #666; font-size: 0.9em;">
        <p>Gerado por <strong>AgentSec</strong></p>
    </footer>
</body>
</html>
"""
        return html
