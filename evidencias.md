# Evidência de execução offline

O analisador Python foi executado contra o arquivo de eventos sintéticos. A execução abaixo foi realizada em um ambiente de execução Python, sem Kali, Metasploitable, DVWA ou conexões de rede.

## Saída observada

```text
192.0.2.10 | FTP | falhas=5 | contas=1 | Falhas concentradas
198.51.100.20 | SMB | falhas=4 | contas=4 | Falhas distribuidas
203.0.113.30 | WEB | falhas=2 | contas=1 | Sem alerta
```

## Testes automatizados

```text
test_concentradas ... ok
test_distribuidas ... ok
test_origens_separadas ... ok
test_servicos_separados ... ok
test_sucesso_nao_e_falha ... ok
test_vazio ... ok

Ran 6 tests
OK
```

A execução terminou com código 0. As seis verificações foram aprovadas. Os exemplos não indicam acessos realmente obtidos: demonstram somente a classificação de padrões nos dados simulados. Não foram produzidas capturas de tela ou resultados de ataques reais.

## Próxima etapa opcional

Em um laboratório próprio e isolado, validar os controles de autenticação e registrar evidências reais, mantendo o escopo, a identidade das contas e a origem dos testes documentados.
