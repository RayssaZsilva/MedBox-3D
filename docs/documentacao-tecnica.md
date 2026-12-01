# Documentação técnica

O MEDBOX 1.0 combina sistemas embarcados, eletrônica, interface web, computação gráfica e fabricação digital. O escopo acadêmico inclui fundamentos de IoT, como aquisição de dados, estado local e interação entre hardware e software. As versões atuais operam localmente.

| Camada | Implementação | Referência |
| --- | --- | --- |
| Controle embarcado | MicroPython, GPIO, I²C, PWM e armazenamento local | [Firmware](../firmware/README.md) |
| Circuito | ESP32 DevKit C V4, DS1307, LCD1602, botões, LEDs e buzzer | [Circuito](../wokwi/diagram.json) |
| Simulação web | React e TypeScript para estado e UI. Vite para execução e build. Three.js, React Three Fiber e Drei para renderização e interação. | [Código web](../src/) |
| Prototipagem | Corpo, bandeja e quatro tampas. Arquivos STL e OpenSCAD. | [Impressão 3D](../impressao-3d/README.md) |

No firmware, o ESP32 lê o RTC e os botões, atualiza a fila e aciona os indicadores. No navegador, [`medbox.ts`](../src/medbox.ts) trata horários, menu e confirmações. [`App.tsx`](../src/App.tsx) conecta esse estado à interface, ao armazenamento e ao som. [`Device.tsx`](../src/Device.tsx) implementa o modelo interativo. O alojamento digital tem uma área de medicamentos separada da câmara eletrônica.

A [arquitetura de hardware](../hardware/arquitetura.md) e o [comparativo de comportamento](funcionamento.md) descrevem as fronteiras entre as versões. Consulte também [testes e limitações](testes-e-validacao.md).
