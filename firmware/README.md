# Firmware MicroPython

[`main.py`](main.py) e [`lcd_api.py`](lcd_api.py) são os arquivos originais da exportação do [projeto Wokwi](https://wokwi.com/projects/478065039342864385). A cópia em [`wokwi/`](../wokwi/) permite abrir o circuito junto aos dois arquivos Python.

- `main.py` configura o ESP32, inicia o I²C e executa o ciclo de leitura do relógio, botões, fila e sinalização. A pausa de 50 ms ocorre no fim de cada ciclo.
- O barramento I²C 0 usa SDA no GPIO21 e SCL no GPIO22. A rotina lê sete registradores do DS1307 em `0x68`, a partir de `0x00`, e decodifica hora e data em BCD. O firmware presume que o RTC esteja ajustado, em formato de 24 horas, e não implementa ajuste ou recuperação de falhas do barramento.
- `lcd_api.py` controla o LCD 16×2 em `0x27`, com transmissão de quatro bits e posicionamento DDRAM. O firmware limita as mensagens a 16 caracteres por linha.
- O botão **OK** mantido por três segundos, no modo normal, abre a seleção. **+** e **−** selecionam o compartimento e alteram cada dígito de `HH:MM`. Um OK curto avança e, no quarto dígito, salva e retorna ao modo normal.
- Os horários e a sequência de configuração são gravados em `horarios.json` no sistema de arquivos MicroPython. A leitura aceita o formato antigo com somente a lista de horários. Sem configuração válida, são usados 08:00, 12:00, 18:00 e 22:00. Não há arquivo de estado inicial no ZIP.
- No minuto programado, a dose entra na fila se ainda não estiver confirmada. Salvar um horário desloca o compartimento para o fim da ordem. Em modo normal, cada OK curto confirma a primeira dose da fila. O LCD mostra o compartimento confirmado por cerca de dois segundos.
- Cada LED acompanha sua dose pendente. O buzzer no GPIO25 emite PWM de 1 kHz, intercalando janelas de aproximadamente 300 ms enquanto houver pendências.

Para reproduzir o circuito, siga o [guia Wokwi](../wokwi/README.md). Para uma bancada física, ajuste o RTC, valide as interfaces elétricas e copie os dois arquivos para a raiz do ESP32 com MicroPython. O comportamento em hardware ainda precisa ser validado. Veja as [diferenças em relação ao simulador web](../docs/funcionamento.md).
