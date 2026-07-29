# `bms-pylon-16s`

A lightweight, robust Python library designed to interface with **SG Power 16S / Pylontech protocol Battery Management Systems (BMS)** via **RS485 serial communication**.

It handles raw hex frame requests, parses multi-cell voltages, temperatures, total voltage, absolute current, state of charge (SOC), remaining capacity, and cycle counts out of the box.

---

## Features

* **RS485 Serial Integration:** Sends custom hex command frames (`~20024642E00202FD33\r`) and strips response payloads cleanly.
* **Cell Voltage Breakdown:** Extracts individual voltages for all 16 cells, alongside automated calculations for average, minimum, and maximum cell voltages (`cellVoltageAvg`).
* **Environmental & Operational Metrics:** Reads multiple temperature sensors, average temperature, total voltage, absolute current, cycle count, and calculated SOC.
* **Developer Friendly:** Structured as a reusable modular package ready for local development, home automation systems, or IoT cloud syncing.

---

## Project Structure

```text
bms-pylon-16s/
│
├── bms_pylon/              # Package directory
│   ├── __init__.py         # Package exports
│   └── reader.py           # Core RS485 communication & hex parsing logic
│
├── setup.py                # Package installation metadata
└── README.md               # Documentation

```

---

## Installation

You can install this library directly via pip from GitHub or locally for development.

### 1. Install Directly from GitHub (Recommended for Production / Raspberry Pi)

If you want to install it straight into your main project without cloning the repository manually:

```bash
pip install git+https://github.com/areesmoon/bms-pylon-16s.git

```

To update to the latest version later:

```bash
pip install --upgrade git+https://github.com/areesmoon/bms-pylon-16s.git

```

### 2. Local Editable Installation (Recommended for Development)

If you are developing or modifying the package locally:

1. Clone or place this repository in your workspace.
2. Navigate into the package folder and install it in editable mode:

```bash
pip install -e .

```

---

## Quick Start Usage

Here is a simple example of how to import and use the library in your main project script:

```python
from bms_pylon import SGPower16S

# Initialize the BMS reader (Use 'COM9' on Windows or '/dev/ttyUSB0' on Raspberry Pi)
bms = SGPower16S(port='COM9', baudrate=9600, timeout=3)

# Fetch and parse telemetry data
data = bms.get_data()

if data.get("success"):
    print("==========================================")
    print("🔋 SG POWER 16S BMS TELEMETRY")
    print("==========================================")
    print(f"⚡ Total Voltage  : {data['voltage']} V")
    print(f"⚡ Absolute Current: {data['current_abs']} A")
    print(f"📊 SOC (Percent)  : {data['soc']}%")
    print(f"🔋 Remaining AH   : {data['ah']} Ah / {data['total_ah']} Ah")
    print(f"🔄 Cycle Count    : {data['cycles']}")
    print(f"⚡ Avg Cell Volt  : {data['avg_cell']} V")
    print(f"🌡️ Avg Temperature: {data['temperature']} °C")
    print("------------------------------------------")
    print("Detail Cell Voltages (1-16):")
    for idx, v in enumerate(data['cell_voltages']):
        print(f"  Cell #{idx + 1:02d}: {v:.3f} V")
    print("==========================================")
else:
    print(f"❌ Failed to read BMS: {data.get('error')}")

```

---

## Author

* **Arees Moonawar** ([@areesmoon](https://www.google.com/search?q=https://github.com/areesmoon))

---

## License

This project is open-source and available under the [MIT License](https://www.google.com/search?q=LICENSE).