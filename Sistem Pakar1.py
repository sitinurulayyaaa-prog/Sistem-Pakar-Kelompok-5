def expert_system_anak():
    # Header Laporan Output
    print("="*60)
    print("       SISTEM PAKAR DIAGNOSA INFEKSI VIRUS PADA ANAK      ")
    print("          Metode: Forward Chaining (Data-Driven)          ")
    print("="*60)

    # Inisialisasi Working Memory (Input Fakta)
    print("\n[INSTRUKSI]: Jawab pertanyaan berikut berdasarkan observasi klinis.")
    print("Ketik 'y' untuk Ya, atau 'n' untuk Tidak.\n")

    fakta = {
        "G01": input("> Apakah anak mengalami Demam Tinggi? ").lower() == 'y',
        "G02": input("> Apakah ada gejala Batuk/Pilek? ").lower() == 'y',
        "G03": input("> Apakah Mata anak terlihat merah/berair? ").lower() == 'y',
        "G04": input("> Apakah muncul Ruam Merah yang menyebar? ").lower() == 'y',
        "G05": input("> Apakah muncul Gelembung berisi cairan? ").lower() == 'y',
        "G06": input("> Apakah anak merasa sangat Gatal? ").lower() == 'y',
        "G07": input("> Apakah terdapat Sariawan di dalam mulut? ").lower() == 'y',
        "G08": input("> Apakah muncul Bintik Merah di tangan/kaki? ").lower() == 'y'
    }

    # Mesin Inferensi (Inference Engine)
    hasil_diagnosa = None
    saran = ""

    # Evaluasi Rule 1 (Campak)
    if fakta["G01"] and fakta["G02"] and fakta["G03"] and fakta["G04"]:
        hasil_diagnosa = "CAMPAK (MORBILI)"
        saran = "Segera berikan Vitamin A konsentrasi tinggi dan jauhkan dari bayi lain."
    
    # Evaluasi Rule 2 (Cacar Air)
    elif fakta["G01"] and fakta["G05"] and fakta["G06"]:
        hasil_diagnosa = "CACAR AIR (VARICELLA)"
        saran = "Berikan bedak salisilat untuk gatal dan jangan memecahkan gelembung."
    
    # Evaluasi Rule 3 (Flu Singapura)
    elif fakta["G01"] and fakta["G07"] and fakta["G08"]:
        hasil_diagnosa = "FLU SINGAPURA (HFMD)"
        saran = "Berikan asupan cairan dingin untuk meredakan nyeri sariawan."
    
    # Output Final
    print("\n" + "-"*30 + " KESIMPULAN " + "-"*30)
    if hasil_diagnosa:
        print(f"HASIL : {hasil_diagnosa}")
        print(f"SARAN : {saran}")
    else:
        print("HASIL : Tidak Ditemukan Penyakit Menular yang Cocok.")
        print("SARAN : Lakukan observasi lanjutan atau cek ke fasilitas kesehatan.")
    print("-" * 72)

if __name__ == "__main__":
    expert_system_anak()