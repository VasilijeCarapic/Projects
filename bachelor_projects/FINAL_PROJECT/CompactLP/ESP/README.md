# CompactLP - ESP8266 Firmware

## 1. Short Goal / Overview
Network bridge and web server firmware for the ESP8266 module, bridging UART messages from the STM32 microcontroller to TCP/UDP clients and a web log interface.

## 2. Architecture, Interfaces, and Tools Used
- **Architecture:** Modular C++ firmware handling Wi-Fi configuration (STA/AP/AP+STA), TCP server, HTTP server, command parsing (`CommandParser`, `ServerParamsParser`), and UDP stream linking.
- **Tools:** PlatformIO, C++, ESP8266 Arduino core.
- **Interfaces:** UART (with STM32), Wi-Fi / TCP / UDP / HTTP (with GUI / clients).

## 3. How to Build, Simulate, or Run
Build and flash using PlatformIO:
```bash
pio run
pio run --target upload
```

## 4. Verification / Results
TBD
