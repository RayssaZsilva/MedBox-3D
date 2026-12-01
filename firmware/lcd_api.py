from time import sleep_ms

class LcdApi:
    LCD_CLR = 0x01
    LCD_HOME = 0x02
    LCD_ENTRY_MODE = 0x06
    LCD_DISPLAY_ON = 0x0C
    LCD_FUNCTION = 0x28
    LCD_SET_DDRAM = 0x80

    def __init__(self, i2c, addr=0x27):
        self.i2c = i2c
        self.addr = addr
        self.backlight = 0x08

        sleep_ms(50)
        for cmd in (0x03, 0x03, 0x03, 0x02):
            self._write4(cmd, 0)
            sleep_ms(5)

        for cmd in (self.LCD_FUNCTION, self.LCD_DISPLAY_ON,
                    self.LCD_CLR, self.LCD_ENTRY_MODE):
            self.command(cmd)

    def _write4(self, nibble, rs):
        data = (nibble << 4) | self.backlight | rs
        self.i2c.writeto(self.addr, bytes([data | 0x04]))
        self.i2c.writeto(self.addr, bytes([data & ~0x04]))

    def _send(self, value, rs):
        self._write4(value >> 4, rs)
        self._write4(value & 0x0F, rs)

    def command(self, value):
        self._send(value, 0)
        sleep_ms(2)

    def clear(self):
        self.command(self.LCD_CLR)

    def move_to(self, col, row):
        self.command(self.LCD_SET_DDRAM | (0x40 * row + col))

    def putstr(self, text):
        for char in text:
            self._send(ord(char), 1)