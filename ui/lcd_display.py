# ui/lcd_display.py
from lcd_i2c import LCD_I2C

lcd = None

def setup_lcd():
    global lcd
    lcd = LCD_I2C(39, 16, 2)
    lcd.backlight.on()

def display(line1, line2):
    lcd.cursor.setPos(0, 0)
    lcd.write_text(line1[:16].ljust(16))
    lcd.cursor.setPos(1, 0)
    lcd.write_text(line2[:16].ljust(16))