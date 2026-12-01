# Componentes

| Qtd. | Componente | Referência no circuito |
| ---: | --- | --- |
| 1 | ESP32 DevKit C V4 | Controlador central dos quatro compartimentos |
| 1 | LCD 16×2 com interface I²C | Wokwi LCD1602, `0x27` no firmware |
| 1 | RTC DS1307 | `0x68`, alimentação de 5 V |
| 4 | LEDs vermelhos | Um por compartimento |
| 4 | Resistores de 220 Ω | Um em série com cada LED |
| 1 | Buzzer | Saída PWM no GPIO25 |
| 3 | Botões momentâneos | OK, + e − |
| — | Cabos e conexões | Sinais, 5 V e terra comum |
| 1 | Alimentação da bancada | USB compatível com o ESP32, considerando a corrente dos periféricos |

Selecione módulos, conectores, tradutor I²C e acionador de buzzer conforme as especificações das peças físicas. O RTC do diagrama é o **DS1307**. Confira as dimensões reais dos componentes de painel antes de fabricar a caixa. Guias de [pinagem](pinagem.md) e [montagem](montagem.md).
