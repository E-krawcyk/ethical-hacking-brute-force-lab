# Cenários de auditoria

## Escopo e preparação teórica

O laboratório de referência proposto pela DIO utiliza Kali Linux, Metasploitable 2 e DVWA. A infraestrutura seria isolada, com contas descartáveis, snapshots e autorização expressa. Nmap auxilia no inventário de serviços; Medusa é destinado a auditoria de autenticação modular; smbclient é um cliente de compartilhamentos SMB.

Este projeto não executa essas ferramentas nem usa VMs. Os exercícios são análises offline.

## FTP

FTP tradicional é um protocolo legado de transferência de arquivos e não protege a autenticação com criptografia por padrão. Em uma auditoria autorizada, uma evidência deveria distinguir portas acessíveis, autenticação válida e permissões concedidas. Uma mensagem de sucesso aparente não basta: o servidor pode permitir acesso anônimo ou limitar o usuário a um diretório específico.

No CSV, cinco falhas na mesma conta e origem ilustram um padrão compatível com tentativas concentradas. Não há evidência de comprometimento.

## DVWA — Formulário Web

Uma aplicação vulnerável intencionalmente permite estudar os controles de autenticação. Interfaces modernas podem usar tokens CSRF, cookies de sessão, respostas dinâmicas, MFA, redirecionamentos, limites de taxa e verificações adicionais. Uma resposta HTTP 200 não demonstra login bem-sucedido; é necessário distinguir o estado autenticado do conteúdo público e de mensagens de erro.

No CSV, duas falhas isoladas não atingem o limiar escolhido. Isso não significa que o serviço esteja protegido.

## SMB

SMB permite compartilhamento de arquivos e outros recursos. Enumeração é a identificação de informações disponíveis sobre contas e serviços; exposição excessiva facilita ataques a credenciais. Técnicas de spraying distribuem falhas por contas diferentes, enquanto força bruta clássica pode se concentrar em uma só.

Em ambiente autorizado, smbclient serviria para validar a identidade autenticada e permissões efetivas, consultando somente recursos previstos no escopo. O acesso convidado e o acesso anônimo precisam ser diferenciados de uma sessão autenticada. Não foram realizadas consultas SMB reais.

No CSV, quatro contas diferentes com falhas da mesma origem ilustram um padrão distribuído.

## Wordlists e limites

Uma wordlist é uma lista de candidatos. Em laboratórios, ela deve conter somente dados sintéticos, nunca senhas vazadas ou informações de terceiros. Este projeto não inclui uma lista operacional de senhas: o exercício usa registros de resultados fictícios, que são suficientes para demonstrar padrões e controles.

## Falsos positivos

- Um usuário pode digitar a senha incorretamente várias vezes.
- Um serviço automático mal configurado pode produzir falhas repetidas.
- Um proxy compartilhado pode agrupar usuários diferentes sob o mesmo IP.
- Sucesso após falhas pode ser uma recuperação legítima.
- Indisponibilidade, limitação de taxa ou erro de protocolo não equivalem a credencial incorreta.

Correlacionar identidade, horário, origem, dispositivo, logs do serviço e contexto operacional antes de classificar um incidente.
