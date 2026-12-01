# Arquitetura do sistema

Um ESP32 central consulta o RTC, gerencia a fila e aciona a interface. Cada compartimento possui um LED independente. O simulador web reproduz a interação na própria aplicação, sem comunicação com a placa física.

```mermaid
flowchart LR
    B["Botões OK, + e −"] --> E["ESP32 central"]
    E <-->|I²C| R["RTC DS1307"]
    E -->|I²C| L["LCD 16×2"]
    E -->|PWM| Z["Buzzer"]
    E -->|GPIO| D["Quatro LEDs, um por compartimento"]
    E <-->|Arquivo local| P["horarios.json"]
```

O [Wokwi](../wokwi/README.md) executa o firmware com componentes virtuais. A aplicação React e Three.js usa relógio do navegador, estado local e Web Audio. A caixa e suas peças estão na [seção de fabricação](../impressao-3d/README.md).
