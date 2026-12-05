import pyfacecad

cad = pyfacecad.PiFaceCAD()

def main():
    while cad.switches[5].value == 0:
        cad.lcd.backlight_on()
        cad.lcd.write("Hello, World!")
        cad.lcd.cursor_off()
        cad.lcd.blink_off()

if __name__ == "__main__":
    main()

cad.lcd.clear()