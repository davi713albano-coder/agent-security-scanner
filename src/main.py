#!/usr/bin/env python3
"""AgentSec - CLI do Scanner de Seguranca para AI Agents"""

import sys
import os
import json

# Adiciona o diretorio src ao path para importacoes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import click
from scanner import AgentScanner
from reporters.markdown_reporter import MarkdownReporter
from reporters.html_reporter import HTMLReporter


@click.group()
@click.version_option(version="0.1.0", prog_name="agentsec")
def cli():
    """AgentSec - Scanner de Seguranca para AI Agents"""
    pass


@cli.command()
@click.option('--config', '-c', type=click.Path(exists=True), help='Arquivo de configuracao do agente')
@click.option('--dir', '-d', 'directory', type=click.Path(exists=True), help='Diretorio para escanear')
@click.option('--output', '-o', type=str, help='Arquivo de saida para o relatorio')
@click.option('--format', '-f', 'format_', type=click.Choice(['json', 'markdown', 'html'], case_sensitive=False),
              default='json', help='Formato do relatorio')
@click.option('--verbose', '-v', is_flag=True, help='Modo verbose')
def scan(config, directory, output, format_, verbose):
    """Executa scan de seguranca em um agente ou diretorio"""
    scanner = AgentScanner(verbose=verbose)

    targets = []
    if config:
        targets.append(config)
    if directory:
        for root, _, files in os.walk(directory):
            for f in files:
                if f.endswith(('.yaml', '.yml', '.json', '.py')):
                    targets.append(os.path.join(root, f))

    if not targets:
        click.echo("Erro: Forneca --config ou --dir", err=True)
        sys.exit(1)

    click.echo("🔍 Iniciando scan de seguranca...\n")

    all_results = []
    for target in targets:
        try:
            results = scanner.scan_file(target)
            all_results.extend(results)
            if verbose:
                click.echo(f"  ✅ Scaneado: {target}")
        except Exception as e:
            click.echo(f"  ⚠️  Erro ao scanear {target}: {e}", err=True)

    # Relatorio
    report = generate_report(all_results, format_)

    if output:
        with open(output, 'w', encoding='utf-8') as f:
            f.write(report)
        click.echo(f"\n📝 Relatorio salvo em: {output}")
    else:
        click.echo("\n" + report)

    # Resumo
    severity_counts = {'CRITICAL': 0, 'WARNING': 0, 'INFO': 0}
    for r in all_results:
        sev = r.get('severity', 'INFO')
        if sev in severity_counts:
            severity_counts[sev] += 1

    click.echo(f"\n📊 RESUMO:")
    click.echo(f"   🔴 Criticos: {severity_counts['CRITICAL']}")
    click.echo(f"   🟡 Alertas:  {severity_counts['WARNING']}")
    click.echo(f"   🟢 Seguros:  {len(all_results) - severity_counts['CRITICAL'] - severity_counts['WARNING']}")


def generate_report(results, format_):
    """Gera o relatorio no formato solicitado"""
    if format_.lower() == 'json':
        return json.dumps(results, indent=2, ensure_ascii=False)
    elif format_.lower() == 'markdown':
        return MarkdownReporter().generate(results)
    elif format_.lower() == 'html':
        return HTMLReporter().generate(results)
    else:
        return json.dumps(results, indent=2, ensure_ascii=False)


if __name__ == '__main__':
    cli()
