# Digital VLSI Project - Group 23 (DVS25)

## 1. Short Goal / Overview
Hardware-software co-design project implementing high-performance hardware accelerator pipelines (such as Sobel, box, and Gaussian filters) on Zynq/FPGA platforms.

## 2. Architecture, Interfaces, and Tools Used
- **Architecture:** FPGA hardware datapath coupled with software drivers and test scripts.
- **Tools:** VHDL, Xilinx Vivado (`dvs_bypass_pack.xpr`), Xilinx Vitis, Python, Jupyter Notebook (`skripta_deo/dvs_skripta.ipynb`).
- **Interfaces:** AXI/custom stream interfaces, binary firmware/data bins (`.bin`).

## 3. How to Build, Simulate, or Run
1. Open the Xilinx Vivado project file `dvs_bypass_pack.xpr/dvs_bypass_pack/dvs_bypass_pack.xpr`.
2. Run synthesis, implementation, and bitstream generation in Vivado.
3. Execute validation scripts in `skripta_deo/`.

## 4. Verification / Results
Verified through hardware simulation binary outputs (`hw_out.bin`, `sw_ref.bin`) and documented in `DVS_G23_Izvestaj.pdf`.
