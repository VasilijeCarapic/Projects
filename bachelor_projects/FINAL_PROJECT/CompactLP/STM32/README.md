# CompactLP - STM32 Firmware

## 1. Short Goal / Overview
Embedded firmware for the STM32L476RG microcontroller utilizing FreeRTOS for multi-tasking sensor acquisition (INA234 power monitor), command parsing, and UART transmission.

## 2. Architecture, Interfaces, and Tools Used
- **Architecture:** FreeRTOS-based multi-threaded architecture featuring `SensorTask`, `ParserTask`, and `UartTxTask`, communicating via I2C (sensors) and UART (ESP8266 bridge).
- **Tools:** STM32CubeIDE, GCC, STM32L4xx HAL, FreeRTOS.
- **Interfaces:** I2C (INA234 sensors), UART (ESP8266 bridge), GPIO.

## 3. How to Build, Simulate, or Run
Open the workspace in STM32CubeIDE using `.project`, `.cproject`, and `UART_Test_game.ioc`, then build and flash.

## 4. Verification / Results
TBD (Debug configurations and test launch targets included).
