# Funcionamento

1. Configure os horários em `HH:MM`. Cada novo salvamento move o compartimento editado para o fim da sequência.
2. Quando um horário vence, o compartimento passa a pendente. O primeiro pendente na ordem de configuração aparece no LCD. O LED de cada dose pendente permanece ligado.
3. No modo normal, um OK curto confirma apenas o primeiro da fila. O LCD indica a confirmação por cerca de dois segundos. Quando a fila esvazia, o buzzer é silenciado.

| Aspecto | Firmware original | Simulador web |
| --- | --- | --- |
| Relógio e detecção | RTC DS1307. Compara hora e minuto correntes a cada ciclo. | Relógio local do navegador. Detecta horários cruzados entre leituras e oferece modo de teste. |
| Menu | OK por 3 s abre no compartimento 1. Ao avançar da dezena 2 da hora, uma unidade acima de 3 volta a 0. | OK por 3 s preserva a seleção. Ao mudar a dezena para 2, uma unidade acima de 3 é limitada a 3. Há opção de cancelar. |
| Ordem inicial | 1, 2, 3, 4. Ao salvar, o compartimento vai para o fim da sequência completa. | Horários salvos têm prioridade pela ordem de configuração. Horários sem registro vêm depois, na ordem 1, 2, 3, 4. |
| Confirmação | Apenas OK no modo normal. Pendências e confirmações estão em RAM e são zeradas na mudança de data ou no reinício. | OK segue a fila. Os cards permitem confirmar um compartimento diretamente. Confirmações são guardadas por data no LocalStorage. Uma pendência em sessão pode continuar após a meia-noite. |
| Dados e áudio | Horários e ordem em `horarios.json`. Buzzer PWM intermitente. | Horários e ordem no LocalStorage. Áudio sintetizado pelo navegador após escolher **Ativar som**. |
| Interface | LCD e botões do circuito. No modo normal, mostra o relógio ou o primeiro compartimento pendente. | Modelo com tampas e vista interna interativas, LCD 3D e painel web. |

Mais detalhes no [firmware](../firmware/README.md) e no [guia Wokwi](../wokwi/README.md).
