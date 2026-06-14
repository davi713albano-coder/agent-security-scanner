# Contribuindo para o AgentSec

Obrigado por querer contribuir! Toda ajuda e bem-vinda.

## Como contribuir

1. **Fork** o repositorio
2. Crie uma **branch** para sua feature: `git checkout -b feature/minha-feature`
3. Faça commit das alteracoes: `git commit -m 'Adiciona nova regra de deteccao'`
4. Push para a branch: `git push origin feature/minha-feature`
5. Abra um **Pull Request**

## Padrao de codigo

- Use Python 3.9+
- Siga PEP 8
- Adicione testes para novas features
- Documente com docstrings

## Adicionando novas regras de deteccao

Para adicionar uma nova regra:

1. Escolha o detector apropriado (Prompt, Jailbreak, Tool, Data)
2. Adicione a regra no metodo `_load_rules()` ou `_load_dangerous_tools()`
3. Adicione testes em `tests/`
4. Atualize o README se necessario

## Reportando bugs

Use a aba Issues do GitHub com o template de bug report.

## Licenca

Ao contribuir, voce concorda que seu codigo sera licenciado sob MIT.
