import serial
import time


class SGPower16S:
    def __init__(self, port='COM9', baudrate=9600, timeout=3):
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout

    def get_data(self):
        try:
            # 1. Buka koneksi serial ke port RS485
            ser = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=self.timeout
            )

            # 2. Kirim command request analog values
            request_cmd = b"~20024642E00202FD33\r"
            ser.write(request_cmd)
            time.sleep(0.5)

            response = ser.readline()
            ser.close()

            if not response:
                return {"error": "Baterai tidak memberikan respons."}

            # 3. Bersihkan data frame
            clean_data = response.strip().decode('ascii', errors='ignore')
            if not clean_data.startswith('~'):
                return {"error": "Format respons invalid."}

            info_hex = clean_data[1:]
            start_idx = 18

            # 4. Parsing 16 Sel Voltase
            cell_voltages = []
            for i in range(16):
                pos = start_idx + (i * 4)
                mv_val = int(info_hex[pos:pos + 4], 16)
                cell_voltages.append(mv_val / 1000.0)

            avg_cell_voltage = round(sum(cell_voltages) / 16.0, 3) if cell_voltages else 0.0

            # 5. Parsing Tail Data
            tail_idx = start_idx + (16 * 4)
            tail = info_hex[tail_idx:]

            num_temp = int(tail[0:2], 16)
            temperatures = []
            for i in range(num_temp):
                pos = 2 + (i * 4)
                raw_temp = int(tail[pos:pos + 4], 16)
                celsius = (raw_temp / 10.0) - 273.15
                temperatures.append(celsius)

            offset = 2 + (num_temp * 4)
            current_hex = tail[offset:offset + 4]
            voltage_hex = tail[offset + 4:offset + 8]

            # Ambil nilai mutlak besaran arusnya dari serial
            current_val = int(current_hex, 16)
            current_abs = abs(current_val / 10.0)

            total_voltage = int(voltage_hex, 16) / 1000.0

            # --- BAGIAN KAPASITAS, SOC & CYCLE ---
            user_defined = int(tail[offset + 12:offset + 14], 16)
            cycle_count = int(tail[offset + 18:offset + 22], 16)

            if user_defined > 2:
                remain_hex = tail[offset + 22:offset + 28]
                total_hex = tail[offset + 28:offset + 34]
            else:
                remain_hex = tail[offset + 8:offset + 12]
                total_hex = tail[offset + 14:offset + 18]

            remain_ah = int(remain_hex, 16) / 1000.0
            total_ah = int(total_hex, 16) / 1000.0
            soc = (remain_ah / total_ah) * 100 if total_ah > 0 else 0

            # Kembalikan dictionary mentah (tanda arus akan disesuaikan di project utama)
            parsed_data = {
                "success": True,
                "ah": round(remain_ah, 2),
                "total_ah": round(total_ah, 2),
                "soc": round(soc, 1),
                "voltage": round(total_voltage, 2),
                "current_abs": current_abs,
                "soh": 0.0,
                "cycles": cycle_count,
                "temperature": round(sum(temperatures) / len(temperatures), 1) if temperatures else 0.0,
                "cell_voltages": cell_voltages,
                "avg_cell": avg_cell_voltage,
                "min_cell": min(cell_voltages) if cell_voltages else 0.0,
                "max_cell": max(cell_voltages) if cell_voltages else 0.0
            }
            return parsed_data

        except Exception as e:
            return {"success": False, "error": str(e)}