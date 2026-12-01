
from machine import Pin, I2C, PWM
from time import sleep_ms, ticks_ms, ticks_diff
from lcd_api import LcdApi
import json

# ======================================
# MEDBOX 1.0 - COMPONENTES
# ======================================

leds = [
    Pin(18, Pin.OUT),
    Pin(19, Pin.OUT),
    Pin(17, Pin.OUT),
    Pin(16, Pin.OUT)
]

for led in leds:
    led.off()

buzzer = PWM(Pin(25), freq=1000, duty=0)

botao_ok = Pin(26, Pin.IN, Pin.PULL_UP)
botao_mais = Pin(32, Pin.IN, Pin.PULL_UP)
botao_menos = Pin(33, Pin.IN, Pin.PULL_UP)

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
lcd = LcdApi(i2c, 0x27)

# ======================================
# HORARIOS E ORDEM DE CONFIGURACAO
# ======================================

ARQUIVO = "horarios.json"

horarios = [
    [8, 0],
    [12, 0],
    [18, 0],
    [22, 0]
]

# Ordem inicial: 1, 2, 3, 4
ordem = [0, 1, 2, 3]

def salvar_horarios():
    try:
        dados = {
            "horarios": horarios,
            "ordem": ordem
        }

        with open(ARQUIVO, "w") as arquivo:
            json.dump(dados, arquivo)

        print("Horarios e ordem salvos!")
        return True

    except Exception as erro:
        print("Erro ao salvar:", erro)
        return False


def carregar_horarios():
    global horarios, ordem

    try:
        with open(ARQUIVO, "r") as arquivo:
            dados = json.load(arquivo)

        # Compatibilidade com arquivo antigo,
        # que continha apenas a lista de horarios.
        if isinstance(dados, list):
            novos_horarios = dados
            nova_ordem = [0, 1, 2, 3]
        else:
            novos_horarios = dados["horarios"]
            nova_ordem = dados["ordem"]

        if len(novos_horarios) != 4:
            raise ValueError("Quantidade invalida")

        validados = []

        for item in novos_horarios:
            h = int(item[0])
            m = int(item[1])

            if not (0 <= h <= 23 and 0 <= m <= 59):
                raise ValueError("Horario invalido")

            validados.append([h, m])

        nova_ordem = [int(x) for x in nova_ordem]

        if sorted(nova_ordem) != [0, 1, 2, 3]:
            raise ValueError("Ordem invalida")

        horarios = validados
        ordem = nova_ordem

        print("Horarios carregados:", horarios)
        print("Ordem carregada:", ordem)

    except Exception:
        print("Usando configuracao padrao")


carregar_horarios()

# ======================================
# CONTROLE DE MEDICAMENTOS
# ======================================

pendentes = [False] * 4
confirmados = [False] * 4
ultima_data = None

fila = []

confirmacao_tempo = None
compartimento_confirmado = None

# ======================================
# MENU
# ======================================

modo = "normal"
compartimento = 0

digitos = [0, 0, 0, 0]
posicao_digito = 0

mensagem_tempo = None
mensagem_texto = ""

# ======================================
# CONTROLE DOS BOTOES
# ======================================

ok_anterior = 1
mais_anterior = 1
menos_anterior = 1

inicio_ok = None
ok_longo = False

# ======================================
# FUNCOES AUXILIARES
# ======================================

def bcd(valor):
    return (valor // 16) * 10 + (valor % 16)


def mostrar_lcd(linha1, linha2):
    linha1 = linha1[:16]
    linha2 = linha2[:16]

    linha1 += " " * (16 - len(linha1))
    linha2 += " " * (16 - len(linha2))

    lcd.move_to(0, 0)
    lcd.putstr(linha1)

    lcd.move_to(0, 1)
    lcd.putstr(linha2)


def mostrar_mensagem(texto):
    global mensagem_tempo, mensagem_texto

    mensagem_texto = texto
    mensagem_tempo = ticks_ms()


def atualizar_fila():
    global fila

    # A fila segue a ordem de configuracao.
    # Apenas medicamentos pendentes entram.
    fila = [
        i for i in ordem
        if pendentes[i]
    ]


def confirmar_proximo(agora):
    global confirmacao_tempo
    global compartimento_confirmado

    atualizar_fila()

    if not fila:
        return

    i = fila[0]

    pendentes[i] = False
    confirmados[i] = True

    compartimento_confirmado = i + 1
    confirmacao_tempo = agora

    atualizar_fila()

    print("Medicamento confirmado:", i + 1)
    print("Fila restante:", [x + 1 for x in fila])


def registrar_configuracao(i):
    # Remove o compartimento da posicao antiga
    # e coloca no final da sequencia.
    if i in ordem:
        ordem.remove(i)

    ordem.append(i)

    atualizar_fila()

    print("Nova ordem:", [x + 1 for x in ordem])


# ======================================
# LOOP PRINCIPAL
# ======================================

print("MEDBOX 1.0 iniciado!")

while True:

    agora = ticks_ms()

    # ----------------------------------
    # RELOGIO RTC
    # ----------------------------------

    dados = i2c.readfrom_mem(0x68, 0x00, 7)

    segundos = bcd(dados[0] & 0x7F)
    minutos = bcd(dados[1] & 0x7F)
    horas = bcd(dados[2] & 0x3F)

    dia = bcd(dados[4] & 0x3F)
    mes = bcd(dados[5] & 0x1F)
    ano = bcd(dados[6])

    data_atual = (ano, mes, dia)

    # Reinicia confirmacoes ao mudar o dia
    if ultima_data != data_atual:
        pendentes = [False] * 4
        confirmados = [False] * 4
        ultima_data = data_atual

    # ----------------------------------
    # VERIFICACAO DOS HORARIOS
    # ----------------------------------

    for i in range(4):
        hora_med, minuto_med = horarios[i]

        if (horas, minutos) == (hora_med, minuto_med):
            if not confirmados[i]:
                pendentes[i] = True

    atualizar_fila()

    # ----------------------------------
    # LEITURA DOS BOTOES
    # ----------------------------------

    ok = botao_ok.value()
    mais = botao_mais.value()
    menos = botao_menos.value()

    clique_mais = (
        mais == 0 and mais_anterior == 1
    )

    clique_menos = (
        menos == 0 and menos_anterior == 1
    )

    if ok == 0 and ok_anterior == 1:
        inicio_ok = agora
        ok_longo = False

    # OK pressionado por 3 segundos
    if (
        modo == "normal"
        and ok == 0
        and inicio_ok is not None
        and not ok_longo
        and ticks_diff(agora, inicio_ok) >= 3000
    ):
        modo = "selecionar"
        compartimento = 0
        ok_longo = True

    # Clique curto ao soltar o OK
    clique_ok = (
        ok == 1
        and ok_anterior == 0
        and not ok_longo
    )

    # Evita que um clique usado no menu
    # confirme tambem um medicamento.
    modo_anterior = modo

    # ----------------------------------
    # MENU DE CONFIGURACAO
    # ----------------------------------

    if modo == "selecionar":

        if clique_mais:
            compartimento = (compartimento + 1) % 4

        if clique_menos:
            compartimento = (compartimento - 1) % 4

        if clique_ok:
            h, m = horarios[compartimento]

            digitos = [
                h // 10,
                h % 10,
                m // 10,
                m % 10
            ]

            posicao_digito = 0
            modo = "digito"

    elif modo == "digito":

        if posicao_digito == 0:
            limite = 2

        elif posicao_digito == 1:
            limite = 3 if digitos[0] == 2 else 9

        elif posicao_digito == 2:
            limite = 5

        else:
            limite = 9

        if clique_mais:
            digitos[posicao_digito] = (
                digitos[posicao_digito] + 1
            ) % (limite + 1)

        if clique_menos:
            digitos[posicao_digito] = (
                digitos[posicao_digito] - 1
            ) % (limite + 1)

        if clique_ok:

            if posicao_digito < 3:
                posicao_digito += 1

                if (
                    posicao_digito == 1
                    and digitos[0] == 2
                    and digitos[1] > 3
                ):
                    digitos[1] = 0

            else:
                nova_hora = (
                    digitos[0] * 10 + digitos[1]
                )

                novo_minuto = (
                    digitos[2] * 10 + digitos[3]
                )

                horarios[compartimento] = [
                    nova_hora,
                    novo_minuto
                ]

                registrar_configuracao(compartimento)

                if salvar_horarios():
                    mostrar_mensagem("HORARIO SALVO!")
                else:
                    mostrar_mensagem("ERRO AO SALVAR")

                modo = "normal"

    # ----------------------------------
    # CONFIRMACAO PELO OK
    # ----------------------------------

    if modo_anterior == "normal" and clique_ok:
        confirmar_proximo(agora)

    # ----------------------------------
    # ATUALIZACAO DOS BOTOES
    # ----------------------------------

    ok_anterior = ok
    mais_anterior = mais
    menos_anterior = menos

    if ok == 1:
        inicio_ok = None
        ok_longo = False

    # ----------------------------------
    # LEDS
    # ----------------------------------

    for i in range(4):
        if pendentes[i]:
            leds[i].on()
        else:
            leds[i].off()

    # ----------------------------------
    # LCD
    # ----------------------------------

    if modo == "selecionar":

        mostrar_lcd(
            "CONFIGURAR",
            "COMPARTIMENTO {}".format(compartimento + 1)
        )

    elif modo == "digito":

        horario_texto = "{}{}:{}{}".format(
            digitos[0],
            digitos[1],
            digitos[2],
            digitos[3]
        )

        mostrar_lcd(
            "AJUSTAR DIGITO {}".format(posicao_digito + 1),
            horario_texto
        )

    elif (
        mensagem_tempo is not None
        and ticks_diff(agora, mensagem_tempo) < 2000
    ):

        mostrar_lcd(
            mensagem_texto,
            "COMPARTIMENTO {}".format(compartimento + 1)
        )

    elif (
        confirmacao_tempo is not None
        and ticks_diff(agora, confirmacao_tempo) < 2000
    ):

        mostrar_lcd(
            "MEDICAMENTO OK",
            "COMPARTIMENTO {}".format(
                compartimento_confirmado
            )
        )

    elif fila:

        proximo = fila[0] + 1

        mostrar_lcd(
            "HORA DO REMEDIO",
            "COMPARTIMENTO {}".format(proximo)
        )

    else:

        mostrar_lcd(
            "MEDBOX 1.0",
            "Hora {:02d}:{:02d}:{:02d}".format(
                horas, minutos, segundos
            )
        )

    # ----------------------------------
    # BUZZER
    # ----------------------------------

    if fila:

        if (agora // 300) % 2 == 0:
            buzzer.duty(512)
        else:
            buzzer.duty(0)

    else:
        buzzer.duty(0)

    sleep_ms(50)
