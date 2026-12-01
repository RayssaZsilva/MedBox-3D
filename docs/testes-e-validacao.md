# Testes e validação

| Verificação | Resultado |
| --- | --- |
| `npm install` | Concluído. |
| `npm test` | 10 testes aprovados, incluindo edição, fila simultânea, confirmação por data e recuperação de horários. |
| `npm run build` | TypeScript e produção Vite concluídos. O Vite emitiu um aviso de tamanho do bundle. |
| Arquivos do Wokwi | Conferidos com a exportação original, com verificação das ligações e da sintaxe Python. |
| Pacote de impressão | Conferência de integridade do ZIP e identidade com a branch de origem. |
| Links internos | Conferidos os caminhos de arquivos, diretórios e âncoras locais. |

A revisão do firmware confirmou a leitura do RTC, o menu por dígitos, a fila de confirmação e a gravação de horários e ordem. A execução interativa do Wokwi, a bancada física, o fatiamento e a impressão não foram realizados nesta entrega. O resultado físico ainda precisa ser verificado conforme os [guias de montagem](../hardware/montagem.md) e [impressão](../impressao-3d/README.md).

## Roteiro para reprodução

1. No Wokwi, inicie o projeto original, configure quatro doses para o mesmo minuto na ordem 3 → 1 → 4 → 2 e aguarde o RTC chegar ao horário.
2. Confirme uma dose de cada vez e observe LCD, LEDs, buzzer e monitor serial.
3. Reinicie e verifique se horários e ordem foram recuperados. As confirmações do firmware são mantidas apenas em RAM.
4. No simulador web, use o modo de teste para avançar até o próximo alerta. Repita as confirmações pelo OK do modelo e observe os cards.
