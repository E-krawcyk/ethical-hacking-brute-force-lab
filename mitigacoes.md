# Mitigação e resposta

## Prevenção

1. Usar senhas longas, únicas e gerenciadores de senhas; impedir o uso de credenciais conhecidamente comprometidas.
2. Habilitar MFA resistente a phishing onde houver suporte, especialmente para acesso administrativo e remoto.
3. Aplicar controle de taxa de tentativas por conta e avaliar também a origem e os padrões de comportamento. Projetar bloqueios temporários para reduzir abuso sem facilitar negação de serviço.
4. Usar mensagens de erro uniformes, evitando revelar se um usuário existe.
5. Desativar protocolos e autenticações obsoletos quando possível. Preferir SFTP ou FTPS em vez de FTP tradicional.
6. Restringir SMB a redes e identidades autorizadas, manter versões suportadas, aplicar atualizações e avaliar assinatura/criptografia SMB. Assinatura protege a integridade, mas por si só não impede adivinhação de senhas.
7. Aplicar privilégio mínimo, desativar contas inutilizadas e revisar permissões de compartilhamentos.
8. Centralizar registros com horários sincronizados; não armazenar senhas ou tokens nos logs.

## Detecção

- Janela temporal: agrupar falhas por conta, origem e serviço.
- Concentração: uma conta com muitas falhas merece triagem.
- Dispersão: muitas contas com falhas relacionadas podem apontar para spraying.
- Correlacionar com autenticação posterior, alterações de privilégios, sessão e contexto de dispositivo.
- Ajustar limiares ao comportamento normal e medir falsos positivos/negativos.

## Resposta

1. Preservar logs e delimitar o incidente.
2. Verificar se houve autenticação indevida, sem assumir sucesso baseado apenas em uma mensagem.
3. Contornar o risco conforme procedimentos autorizados: revogar sessões suspeitas, redefinir credenciais afetadas e revisar permissões.
4. Corrigir configurações, atualizar serviços e acompanhar reincidência.
5. Documentar evidências, impacto, correções e limitações.

## Referências

- OWASP: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- Microsoft Learn: https://learn.microsoft.com/windows-server/storage/file-server/smb-security-hardening
