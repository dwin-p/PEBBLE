# ui/lcd_display.py
from lcd_i2c import LCD_I2C

lcd = None

_last_lines = ("", "")

def setup_lcd():
    global lcd
    lcd = LCD_I2C(39, 16, 2)
    lcd.backlight.on()

def display(line1, line2):
    global _last_lines
    if lcd is None:
        setup_lcd()

    #lcd.clear()
    line1 = str(line1)[:16].ljust(16)
    line2 = str(line2)[:16].ljust(16)

    if (line1, line2) == _last_lines:
        return

    _last_lines = (line1, line2)

    lcd.cursor.setPos(0, 0)
    lcd.write_text(line1)
    lcd.cursor.setPos(1, 0)
    lcd.write_text(line2)

def display_single(text):
    display(text, "")