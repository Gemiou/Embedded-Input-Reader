import machine  # type: ignore
import time
from time import sleep

button_count = 3
led_count = 9
input_count = 4
button_start_id = 16
led_gpio_start = 7
max_idle_time_ms = 3000

last_button_time_stamp = 0
key_presses = []


def pin_id(pin):
    # Relies on the first set of digits in the Pin string representation
    # to avoid hardcoded string slices that can lead to ValueErrors.
    id_str = ''
    for char in str(pin):
        if char.isdigit():
            id_str += char
        elif id_str:
            break
    return int(id_str) if id_str else -1


def interrupt_callback(pin):
    global last_button_time_stamp
    cur_ts = time.ticks_ms()  # type: ignore
    if time.ticks_diff(cur_ts, last_button_time_stamp) > 200:  # type: ignore
        last_button_time_stamp = cur_ts
        key_presses.append(pin)
        print(f'key press: {pin_id(pin) - button_start_id}')


def clear_key_presses_if_inactive():
    global key_presses, last_button_time_stamp
    if key_presses and time.ticks_diff(time.ticks_ms(), last_button_time_stamp) > max_idle_time_ms:  # type: ignore
        key_presses = []
        print(f'key press sequence cleared after {max_idle_time_ms // 1000}s of inactivity')


def main():
    global key_presses, last_button_time_stamp
    sleep(0.01)
    print('Program starting')

    s1 = machine.Pin(28, machine.Pin.OUT)
    s0 = machine.Pin(27, machine.Pin.OUT)
    mux_in = machine.Pin(26, machine.Pin.IN, machine.Pin.PULL_DOWN)

    buttons = [machine.Pin(button_start_id + i, machine.Pin.IN, machine.Pin.PULL_DOWN)
               for i in range(button_count)]
    for btn in buttons:
        btn.irq(trigger=machine.Pin.IRQ_FALLING, handler=interrupt_callback)

    PASS_CODE = [buttons[1], buttons[1], buttons[2]]
    PASSCODE_LENGTH = len(PASS_CODE)

    out_pins = [machine.Pin(led_gpio_start + i, machine.Pin.OUT) for i in range(led_count)]

    prev_binary_code = -1
    while True:
        binary_code = sum(
            pow(2, sel) * (s1.value(sel // 2) or s0.value(sel % 2) or (sleep(0.02) or mux_in.value()))
            for sel in range(input_count)
        )

        if prev_binary_code != binary_code:
            prev_binary_code = binary_code
            print(f'selected output: {prev_binary_code}')

        sleep(0.1)

        if len(key_presses) >= PASSCODE_LENGTH:
            if key_presses[:PASSCODE_LENGTH] == PASS_CODE:
                print('correct passcode')
                if binary_code < led_count:
                    print(f'toggling: {binary_code}')
                    out_pins[binary_code].toggle()
                else:
                    print(f'invalid output: {binary_code}, valid range: 0-{led_count - 1}')
            else:
                print('wrong passcode\n')
            key_presses = key_presses[PASSCODE_LENGTH:]

        clear_key_presses_if_inactive()


if __name__ == "__main__":
    main()