# Pinagem do ESP32

Conferida em [`diagram.json`](../wokwi/diagram.json) e [`main.py`](../firmware/main.py).

| Função | GPIO | Conexão no Wokwi |
| --- | --- | --- |
| LED 1 | 18 | GPIO → R2 de 220 Ω → ânodo de LED1. Cátodo em GND. |
| LED 2 | 19 | GPIO → R4 de 220 Ω → ânodo de LED2. Cátodo em GND. |
| LED 3 | 17 | GPIO → R3 de 220 Ω → ânodo de LED3. Cátodo em GND. |
| LED 4 | 16 | GPIO → R1 de 220 Ω → ânodo de LED4. Cátodo em GND. |
| Buzzer | 25 | Terminal 2 ao GPIO, terminal 1 ao GND. |
| OK | 26 | `btn1` (verde), contato entre GPIO e GND. |
| + | 32 | `btn3` (preto), contato entre GPIO e GND. |
| − | 33 | `btn2` (vermelho), contato entre GPIO e GND. |
| SDA | 21 | LCD e RTC no mesmo barramento I²C. |
| SCL | 22 | LCD e RTC no mesmo barramento I²C. |

| Dispositivo | Endereço I²C | Alimentação no diagrama |
| --- | --- | --- |
| LCD 1602 I²C | `0x27` | 5 V e GND |
| RTC DS1307 | `0x68` | 5 V e GND |

Os botões são ativos em nível baixo, com pull-up interno. Os módulos de 5 V aparecem ligados diretamente ao barramento no Wokwi. Na bancada, verifique os pull-ups dos módulos e use tradução bidirecional de nível se o lado dos periféricos estiver referenciado a 5 V. Mantenha o lado do ESP32 em 3,3 V e use terra comum. Para o buzzer físico, dimensione o acionamento conforme sua tensão e corrente.
