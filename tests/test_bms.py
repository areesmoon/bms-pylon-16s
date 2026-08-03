import sys
from bms_pylon import SGPower16S

def run_test():
    print("🚀 Memulai uji coba library bms-pylon...")

    # Ganti port sesuai perangkat (misal 'COM1' untuk Windows atau '/dev/ttyUSB0' di Raspberry Pi)
    port_name = 'COM1' if sys.platform.startswith('win') else '/dev/ttyUSB0'
    
    # Dipecah menjadi dua baris agar kompatibel dengan Python versi lama (< 3.8)
    info_msg = f"🔌 Menghubungkan ke port: {port_name}..."
    print(info_msg)

    # Inisialisasi instance
    bms = SGPower16S(port=port_name, baudrate=9600, timeout=3)

    # Ambil data telemetri
    data = bms.get_data()

    if data.get("success"):
        print("\n✅ [SUKSES] Berhasil membaca data BMS!")
        print(f"⚡ Total Voltage   : {data['voltage']} V")
        print(f"⚡ Arus (Current)  : {data['current_abs']} A")
        print(f"📊 SOC (Percent)   : {data['soc']}%")
        print(f"🔋 Sisa Kapasitas  : {data['ah']} Ah / {data['total_ah']} Ah")
        print(f"🔄 Cycle Count     : {data['cycles']}")
        print(f"⚡ Rata-rata Sel   : {data['avg_cell']} V")
        print(f"🌡️ Suhu Rata-rata  : {data['temperature']} °C")
    else:
        print(f"\n❌ [GAGAL] Tidak dapat membaca dari BMS: {data.get('error')}")

if __name__ == "__main__":
    run_test()