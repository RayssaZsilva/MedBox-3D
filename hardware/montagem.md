# Montagem de bancada

1. Com a alimentação desconectada, monte os quatro LEDs com seus resistores de 220 Ω e os três botões entre GPIO e terra. Consulte a [pinagem](pinagem.md).
2. Conecte os módulos LCD e DS1307 ao barramento I²C. Verifique níveis lógicos e alimentação antes de energizar. Conecte o buzzer pelo circuito de acionamento adequado à peça.
3. Ajuste o DS1307 com uma ferramenta compatível e confirme que a hora exibida está correta. Grave os arquivos do [firmware](../firmware/README.md) e teste primeiro em bancada.
4. Configure doses próximas e verifique cada LED, o botão OK, a fila e o buzzer. Reinicie para verificar se os horários foram recuperados.
5. Faça a montagem na caixa após conferir os recortes do painel e a fixação da eletrônica. Use o [guia de impressão](../impressao-3d/README.md) para a bandeja e as tampas.

A sequência é um roteiro de montagem. Os resultados físicos ainda precisam ser registrados.
