# Ethical Hacking — Auditoria de credenciais e detecção de força bruta

Projeto do desafio **Criando um Ataque Brute Force de senhas com Medusa e Kali Linux**, da DIO.

## Objetivo

Investigar os riscos de autenticação fraca em serviços FTP, formulários Web (DVWA) e SMB, compreender o papel do Medusa em uma auditoria autorizada e relacionar esses conceitos a controles de segurança e monitoramento.

**Modalidade:** estudo documental com análise prática offline de eventos sintéticos. As máquinas Kali Linux e Metasploitable 2, o DVWA e o Medusa são estudados conceitualmente; não foram instalados nem executados neste projeto. Não há credenciais reais, acessos obtidos ou capturas de tela de um ataque real.

## Arquitetura de referência

```mermaid
flowchart LR
    A[Kali Linux<br/>Ferramentas de auditoria] --- B[Rede isolada host-only]
    B --- C[Metasploitable 2<br/>FTP e SMB]
    B --- D[DVWA<br/>Aplicação vulnerável]
    E[Eventos de autenticação sintéticos] --> F[Analisador Python offline]
    F --> G[Alertas e recomendações]
```

O diagrama separa o laboratório de referência da prática efetivamente realizada. Em um laboratório físico ou virtual, os alvos devem ser próprios ou expressamente autorizados, isolados da rede de produção e sem exposição à internet. A rede host-only permite interação entre a máquina hospedeira e as VMs; uma rede interna do VirtualBox tem alcance distinto, limitado às VMs conectadas à mesma rede interna.

## Conceitos fundamentais

| Técnica | Característica | Indicador defensivo |
|---|---|---|
| Força bruta | Tentativas repetidas de adivinhar uma credencial | Falhas concentradas em uma conta |
| Ataque de dicionário | Uso de uma lista de candidatos em vez de todas as combinações possíveis | Falhas de autenticação recorrentes |
| Password spraying | Uso de poucos candidatos distribuídos por várias contas | Muitas contas distintas com falhas relacionadas |
| Credential stuffing | Reutilização de pares de credenciais expostos em vazamentos | Tentativas suspeitas com contas diversas |

Medusa é uma ferramenta modular de auditoria de autenticação que trabalha com diferentes serviços e tentativas concorrentes. A concorrência não garante resultados confiáveis: limites do servidor, falhas de transporte e comportamento da autenticação podem alterar a interpretação.

## Cenários estudados

| Serviço | Vulnerabilidade | Validação conceitual | Mitigação |
|---|---|---|---|
| FTP | Credenciais fracas e ausência de proteção do canal no FTP tradicional | Confirmar sessão legítima de conta de laboratório, sem alterar arquivos | Preferir SFTP ou FTPS; restringir acesso e monitorar falhas |
| DVWA / Web | Login com controles insuficientes | Confirmar identidade e estado autenticado, não apenas código HTTP | MFA, respostas de erro uniformes, limitação de tentativas e monitoramento |
| SMB | Contas com senhas previsíveis e permissões excessivas | Verificar identidade e compartilhamentos autorizados com cliente SMB | Restringir exposição, desativar versões legadas quando possível, limitar privilégios e auditar eventos |

Veja [estudo dos cenários](cenarios.md) e [medidas de defesa](mitigacoes.md).

## Prática offline

O repositório analisa um arquivo CSV com eventos fictícios para demonstrar como padrões de falha podem ser diferenciados.

- Nenhuma conexão de rede é aberta.
- O programa não testa senhas, não autentica em servidores e não descobre usuários.
- Os endereços IP de exemplo pertencem a faixas reservadas para documentação.
- Os limiares são didáticos, não parâmetros recomendados universalmente.

### Executar

Requisitos: Python 3.9 ou superior; apenas biblioteca padrão.

```bash
python3 analisar_eventos.py eventos.csv
python3 -m unittest discover -v
```

### Resultado esperado do conjunto sintético

| Origem | Serviço | Falhas | Contas distintas com falhas | Classificação |
|---|---|---:|---:|---|
| 192.0.2.10 | FTP | 5 | 1 | Falhas concentradas |
| 198.51.100.20 | SMB | 4 | 4 | Falhas distribuídas |
| 203.0.113.30 | WEB | 2 | 1 | Sem alerta no limiar didático |

Uma autenticação bem-sucedida associada a falhas anteriores requer investigação adicional: não prova por si só comprometimento. O analisador utiliza todo o CSV como uma janela didática única, sem pretender substituir um SIEM.

## Estrutura

- [cenarios.md](cenarios.md): ferramentas, conceitos, validação e limitações.
- [mitigacoes.md](mitigacoes.md): controles preventivos, detecção e resposta.
- [eventos.csv](eventos.csv): registros totalmente sintéticos.
- [analisar_eventos.py](analisar_eventos.py): classificação de padrões.
- [test_analisar_eventos.py](test_analisar_eventos.py): testes unitários.
- [evidencias.md](evidencias.md): registro da execução offline.

## Reflexão

Ferramentas clássicas ajudam a entender o funcionamento dos protocolos e os pontos em que a autenticação pode falhar. IA pode auxiliar na triagem de registros, mas não substitui o conhecimento técnico, a validação de evidências e o controle de autorização. MFA reduz o risco de ataques baseados exclusivamente na senha; serviços legados e sessões já estabelecidas precisam de controles próprios. O objetivo de uma auditoria responsável é reduzir o risco, não apenas obter acesso.

## Referências

- [Kali Linux](https://www.kali.org/)
- [Medusa](http://www.foofus.net/jmk/medusa/medusa.html)
- [DVWA](https://github.com/digininja/DVWA)
- [Nmap — referência](https://nmap.org/book/)
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Microsoft — SMB security hardening](https://learn.microsoft.com/windows-server/storage/file-server/smb-security-hardening)


## Como interpretar os resultados

O programa agrupa os eventos por origem e serviço. No FTP, cinco falhas na mesma conta atingem o limite de concentração. No SMB, cada conta falha apenas uma vez. Uma regra que observasse só a repetição por conta perderia esse caso. O segundo critério sinaliza as quatro contas distintas, mas os registros não revelam se a mesma senha foi usada.

Na Web, duas falhas são seguidas por um sucesso. O programa conta apenas as falhas e não avalia a sequência temporal. Para entender o impacto dessa limitação, vale perguntar se cinco erros em um minuto e cinco erros ao longo de um mês mereceriam a mesma prioridade. Hoje, o programa trata os dois casos da mesma forma.

## Desenvolvimento assistido por inteligência artificial

Optei pela modalidade documental do desafio, com uma análise offline de eventos simulados. Utilizei o ChatGPT para estruturar e redigir a documentação, gerar o código Python e os dados fictícios, além de elaborar e executar os seis testes automatizados. Os [resultados dos testes](evidencias.md) se referem exclusivamente à análise offline.
