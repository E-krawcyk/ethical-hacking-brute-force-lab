# Ethical Hacking — Auditoria de credenciais e detecção de força bruta

Projeto do desafio **Criando um Ataque Brute Force de senhas com Medusa e Kali Linux**, da DIO.

## Como escolhi o formato do projeto

Uma dúvida que tive durante o curso foi se eu precisava montar duas máquinas virtuais para fazer a entrega. O enunciado também permitia documentar o estudo e incluir exemplos de código. Escolhi esse caminho e parti de uma pergunta que dá para investigar com registros fictícios de FTP, Web e SMB.

**O que muda quando várias tentativas de login falham em uma única conta ou em contas diferentes?**

A parte prática usa Python para ler um arquivo CSV e comparar os dois padrões. Kali Linux, Medusa, Metasploitable 2 e DVWA fazem parte do estudo teórico. Não executei essas ferramentas nem realizei tentativas de acesso.

## Arquitetura de referência

```mermaid
flowchart LR
    A[Kali Linux<br/>Ferramentas de auditoria] --- B[Rede isolada host-only]
    B --- C[Metasploitable 2<br/>FTP e SMB]
    B --- D[DVWA<br/>Aplicação vulnerável]
    E[Eventos de autenticação sintéticos] --> F[Analisador Python offline]
    F --> G[Alertas e recomendações]
```

A rede do diagrama representa o laboratório proposto pelo curso. O analisador funciona separadamente, apenas com o arquivo CSV. No VirtualBox, uma rede *host-only* inclui o computador hospedeiro. Já uma rede interna conecta apenas as VMs da mesma rede interna.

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

## O que os exemplos mostram

No FTP, as cinco falhas ocorreram na mesma conta. No SMB, houve quatro falhas, uma por conta. Se eu olhasse apenas para quantas vezes cada usuário errou, o caso do SMB passaria despercebido. Contar também as contas distintas por origem e serviço ajuda a perceber esse padrão. Como o arquivo não contém senhas, não dá para afirmar que alguém usou a mesma senha nas quatro contas.

No exemplo Web, houve duas falhas seguidas de um login bem-sucedido. Pode ter sido alguém que errou a senha e acertou na terceira vez. Só com esses dados, não dá para saber quem entrou.

## Estrutura

- [cenarios.md](cenarios.md): ferramentas, conceitos, validação e limitações.
- [mitigacoes.md](mitigacoes.md): controles preventivos, detecção e resposta.
- [eventos.csv](eventos.csv): registros totalmente sintéticos.
- [analisar_eventos.py](analisar_eventos.py): classificação de padrões.
- [test_analisar_eventos.py](test_analisar_eventos.py): testes unitários.
- [evidencias.md](evidencias.md): registro da execução offline.

## O que eu investigaria a seguir

O programa lê o arquivo inteiro sem considerar o horário dos eventos. Para a mesma conta, origem e serviço, cinco erros em um minuto e cinco erros ao longo de um mês geram o mesmo alerta. Uma próxima melhoria seria comparar os resultados usando intervalos de tempo diferentes.

Esse exemplo também mostra por que vale entender o que cada ferramenta mede. O Medusa é estudado no curso como ferramenta de auditoria de autenticação. Já o script deste projeto trabalha com registros existentes. A IA pode ajudar a resumir esses registros, mas a conclusão depende dos dados disponíveis. Em um serviço com autenticação multifator (MFA), por exemplo, seria importante saber se o segundo fator foi solicitado e concluído.

## Referências

- [Kali Linux](https://www.kali.org/)
- [Medusa](http://www.foofus.net/jmk/medusa/medusa.html)
- [DVWA](https://github.com/digininja/DVWA)
- [Nmap — referência](https://nmap.org/book/)
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Microsoft — SMB security hardening](https://learn.microsoft.com/windows-server/storage/file-server/smb-security-hardening)


## Desenvolvimento assistido por inteligência artificial

Utilizei o ChatGPT para estruturar e redigir a documentação, gerar o código Python e os dados fictícios, além de elaborar e executar os seis testes automatizados. Os [resultados dos testes](evidencias.md) se referem exclusivamente à análise offline.
