# VLSI Design - Phase 1 (Group 16)

## 1. Short Goal / Overview
Phase 1 VLSI project implementing foundational hardware datapath components in VHDL, including an FIR filter, odd-even merge sorting network, and RAM/FIFO buffer structures.

## 2. Architecture, Interfaces, and Tools Used
- **Architecture:** Synchronous VHDL modules (`fir_filtar.vhd`, `odd_even_merge.vhd`, `ram_fifo.vhd`) with testbenches (`tb_fir_filtar.vhd`, `tb_odd_even_merge.vhd`).
- **Tools:** Xilinx Vivado (`Vlsidom.xpr`), VHDL simulator, Python utility (`signal_to_img.py`).
- **Interfaces:** VHDL testbench signals and VCD waveform logging (`test_cleaned.vcd`).

## 3. How to Build, Simulate, or Run
1. Open `Vlsidom.xpr` in Xilinx Vivado.
2. Run behavioral and timing simulations using the testbenches.
3. Process simulation signals with `signal_to_img.py`.

## 4. Verification / Results
Simulation waveforms verified and logged in `test_cleaned.vcd`.
