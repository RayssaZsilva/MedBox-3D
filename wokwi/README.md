# Simulação eletrônica no Wokwi

1. Abra o [projeto original](https://wokwi.com/projects/478065039342864385) no navegador e inicie a simulação com o botão ▶.
2. Para reproduzir em outro projeto, crie um projeto ESP32 com MicroPython e copie o conteúdo de [`diagram.json`](diagram.json), [`main.py`](main.py) e [`lcd_api.py`](lcd_api.py) para arquivos com os mesmos nomes na raiz do projeto Wokwi. O diagrama registra a placa `board-esp32-devkit-c-v4` e o ambiente MicroPython `micropython-20260406-v1.28.0`. A exportação não declara bibliotecas adicionais.
3. Segure o botão verde (**OK**) por três segundos. Use o botão preto (**+**) e o vermelho (**−**) para escolher o compartimento. Um toque em OK entra na edição. Ajuste cada dígito e avance com OK. O último OK salva o horário. O monitor serial informa a nova ordem e o resultado do salvamento.
4. Para observar um alerta, configure um horário próximo ao indicado no LCD. Quando houver pendências, toque em OK no modo normal para confirmar uma por vez. O monitor serial informa a confirmação e a fila restante.

Os arquivos coincidem com os entregues na exportação. [`wokwi-project.txt`](wokwi-project.txt) registra a origem. Ao atualizar uma exportação, sincronize os dois Python com [`firmware/`](../firmware/). Para a montagem física, consulte a [pinagem e as diferenças elétricas](../hardware/pinagem.md).
