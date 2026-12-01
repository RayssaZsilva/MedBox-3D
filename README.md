<h1 align="center">
<img src="https://img.icons8.com/?size=100&id=gW3DjC1I40jY&format=png&color=000000" width="90" alt="MDB"/>
<br>
MEDBOX 1.0 — Projeto acadêmico
</h1>

<p align="center">
<img alt="Estado: protótipo acadêmico" src="https://img.shields.io/badge/estado-prot%C3%B3tipo_acad%C3%AAmico-9b72cf">
<img alt="Firmware: MicroPython" src="https://img.shields.io/badge/firmware-MicroPython-9b72cf">
<img alt="Simulador: React e Three.js" src="https://img.shields.io/badge/simulador-React_e_Three.js-9b72cf">
</p>

[Projeto](#projeto) · [Funcionalidades](#funcionalidades) · [Arquitetura](#arquitetura) · [Execução](#execução) · [Repositório](#repositório) · [Limitações](#limitações) · [Autoria](#autoria)

**[Abrir simulador 3D na Vercel](https://med-box-3-d.vercel.app)** · **[Abrir projeto original no Wokwi](https://wokwi.com/projects/478065039342864385)** · **[Baixar arquivos de impressão](impressao-3d/MEDBOX-STL.zip)**

## Projeto

O MEDBOX 1.0 é um protótipo acadêmico de organizador de medicamentos com quatro compartimentos. O projeto explora como sinalizar qual dose está prevista para determinado horário e registrar a confirmação individual quando mais de uma dose estiver pendente.

O objetivo é integrar sistemas embarcados, fundamentos de Internet das Coisas, eletrônica, desenvolvimento web, computação gráfica 3D, prototipagem e fabricação digital. A versão eletrônica é reproduzível no Wokwi. A versão web permite explorar o fluxo e o modelo interativo no navegador.

## Funcionalidades

- Quatro horários independentes, configuráveis por dígito pelos botões OK, + e −.
- Relógio, mensagens no LCD, quatro LEDs e alerta sonoro.
- Fila de confirmação individual pela ordem de configuração e salvamento local dos horários.
- No navegador, tampas interativas com abertura nominal de 108°, vista da câmara eletrônica, modo de teste e cards de doses.
- Na fabricação, corpo, bandeja e tampas separados para impressão e montagem.

## Arquitetura

```mermaid
flowchart LR
    R["RTC DS1307 e botões"] --> E["ESP32 central"]
    E --> S["LCD, buzzer e quatro LEDs"]
    E --> H["Horários e ordem no arquivo local"]
    W["Wokwi"] -. simula .-> E
    V["Simulador web"] --> C["Modelo 3D, relógio e estado no navegador"]
    F["Arquivos STL"] --> M["Caixa, bandeja e quatro tampas"]
```

| Área | Tecnologias |
| --- | --- |
| Controle e eletrônica | ESP32 DevKit C V4, MicroPython, I²C, DS1307, LCD 16×2, GPIO e PWM |
| Simulação | Wokwi para o circuito. React, TypeScript e Vite para a aplicação web. Three.js, React Three Fiber e Drei para a cena 3D. |
| Fabricação | OpenSCAD, arquivos STL e fatiador compatível |

A [arquitetura de hardware](hardware/arquitetura.md) detalha as conexões. Consulte o [comparativo](docs/funcionamento.md) para as diferenças entre o firmware e a versão web.

## Execução

O simulador requer Node.js **22.18 ou superior**. Na raiz do repositório:

```sh
npm install
npm run dev
npm test
npm run build
```

Abra o endereço local informado pelo Vite. Use **Ativar som** para ouvir alertas e **Modo de teste** para avançar até o próximo horário. Segure **OK** por três segundos para configurar uma dose, ajuste cada dígito com **+** e **−** e avance com **OK**. Em operação normal, um toque em **OK** confirma a primeira dose da fila. Clique nas tampas para abri-las e use **Interna** para inspecionar a câmara eletrônica.

Para executar a versão embarcada na simulação eletrônica, siga o [guia Wokwi](wokwi/README.md).

## Repositório

| Caminho | Conteúdo |
| --- | --- |
| [`src/`](src/) | Simulador 3D e testes |
| [`firmware/`](firmware/README.md) | Código MicroPython original e descrição |
| [`wokwi/`](wokwi/README.md) | Diagrama original e projeto reproduzível |
| [`hardware/`](hardware/arquitetura.md) | [Componentes](hardware/componentes.md), [pinagem](hardware/pinagem.md) e [montagem](hardware/montagem.md) |
| [`impressao-3d/`](impressao-3d/README.md) | ZIP original e guia de impressão |
| [`docs/`](docs/documentacao-tecnica.md) | Documentação técnica, [evolução](docs/evolucao-do-projeto.md), [funcionamento](docs/funcionamento.md) e [validação](docs/testes-e-validacao.md) |
| [`assets/`](assets/README.md) | Espaço para registros visuais reais |

## Limitações

O MEDBOX é um protótipo acadêmico, sem certificação como dispositivo médico. O firmware depende de um RTC ajustado e armazena as confirmações diárias apenas em RAM. As versões operam localmente. Os recortes das peças impressas são provisórios e precisam ser conferidos com os componentes físicos. A malha de visualização do simulador é distinta dos arquivos de fabricação.

**Próximas etapas.** Validar o funcionamento em bancada, conferir recortes e folgas com os componentes reais, imprimir uma montagem de teste e registrar os resultados.

## Autoria

Projeto mantido no repositório [RayssaZsilva/MedBox-3D](https://github.com/RayssaZsilva/MedBox-3D). O [projeto eletrônico original](https://wokwi.com/projects/478065039342864385) está referenciado na exportação do Wokwi.
