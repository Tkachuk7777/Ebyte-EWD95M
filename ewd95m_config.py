#!/usr/bin/env python3
import serial
import time
import sys

PORT = '/dev/ttyUSB0'
BAUD = 9600

def send_cmd(ser, cmd_hex, read_len=6):
    ser.reset_input_buffer()
    ser.write(bytes.fromhex(cmd_hex))
    time.sleep(0.3)
    return ser.read(read_len).hex()

def main():
    try:
        ser = serial.Serial(PORT, BAUD, timeout=1)
    except Exception as e:
        print(f"❌ Ошибка открытия порта {PORT}: {e}")
        sys.exit(1)

    print("--- Текущие параметры ---")
    print(f"Версия: {send_cmd(ser, 'C3C3C3', 4)}")
    
    params = send_cmd(ser, 'C1C1C1')
    print(f"Параметры (HEX): {params}")
    print(f"  ADDH: 0x{params[2:4]}, ADDL: 0x{params[4:6]}")
    print(f"  SPED: 0x{params[6:8]}")
    print(f"  CHAN: 0x{params[8:10]}")
    print(f"  OPT:  0x{params[10:12]}")

    # Пример записи: Адрес 10 (0x000A), Канал 5 (0x05)
    # C0 + 00 0A + 18 + 05 + 40
    new_params = 'C0000A180540'
    print(f"\n--- Запись новых параметров: {new_params} ---")
    ack = send_cmd(ser, new_params)
    print(f"Ответ на запись: {ack}")
    
    check = send_cmd(ser, 'C1C1C1')
    if check == new_params.lower():
        print("✅ УСПЕХ: Параметры записаны и проверены!")
    else:
        print("❌ ОШИБКА: Параметры не совпадают!")

    ser.close()

if __name__ == '__main__':
    main()
