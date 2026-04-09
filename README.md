# Embedded Systems Fundamentals - Passcode LED Toggler

This project is a MicroPython-based embedded application simulated on Wokwi. It features a security passcode system that controls a set of LEDs by reading a multiplexed slider switch.

## Project Simulation 
You can view and simulate this project on Wokwi here:
[Wokwi Project Link](https://wokwi.com/projects/460814176766218241)

## Features

- **Passcode Authentication System**: Uses 3 push-buttons to read secure key presses. The passcode sequence clears automatically if there are 3 seconds of inactivity.
- **Multiplexer Integration**: Reads a 4-bit value using a hardware multiplexer to determine which LED to activate once the correct passcode is entered.
- **LED Output Control**: Once authenticated, the board targets 9 LEDs and toggles the one corresponding to the selected multiplexer output.

## Hardware Setup

| Component | Quantity | Pins Used | Description |
|-----------|----------|-----------|-------------|
| **Push Buttons** | 3 | `16`, `17`, `18` | Used for entering the passcode sequence. |
| **LEDs** | 9 | `7` through `15` | Visual output. Target LED corresponds to the multiplexer switch state. |
| **Multiplexer** | 1 | `26` (IN), `27` (S0), `28` (S1) | Evaluates a 4-bit selector for deciding which LED should be toggled. |

## How to Operate

1. **Select an LED**: Use the switches attached to the multiplexer to select a binary output mapped between `0` and `8` (the LEDs).
2. **Enter Passcode**: Press the keys in the following sequence to authenticate:
   - Button 1 (Pin 17)
   - Button 1 (Pin 17)
   - Button 2 (Pin 18)
3. **Toggle Event**: If the passcode is correct and the multiplexer reading corresponds to a valid LED index (0-8), that specific LED will toggle on/off.

## Requirements

- Python IDE / Wokwi Simulator
- MicroPython firmware flashed onto the board (e.g. Raspberry Pi Pico)
