import json

def backward_chaining(rules, facts, goal):
    """
    Fungsi untuk menjalankan inferensi backward chaining (rekursif).
    
    :param rules: list, basis pengetahuan
    :param facts: set, fakta yang diketahui (bisa diupdate)
    :param goal: str, tujuan yang ingin dibuktikan
    :return: bool, True jika goal terbukti, False jika tidak
    """
    
    # trace_path: list untuk melacak alur pembuktian
    trace_path = []

    def solve(current_goal):
        """Fungsi helper rekursif untuk backward chaining"""
        
        # Basis 1: Jika goal adalah fakta yang sudah diketahui
        if current_goal in facts:
            print(f"    - Bukti ditemukan (Fakta Awal): {current_goal}")
            return True

        # relevant_rules: aturan yang konklusinya = goal
        relevant_rules = [r for r in rules if r["then"] == current_goal]

        if not relevant_rules:
            # Basis 2: Tidak ada aturan untuk membuktikan goal
            print(f"    - Tidak ada aturan untuk membuktikan: {current_goal}. Gagal.")
            return False

        # Mencoba setiap aturan yang relevan
        for rule in relevant_rules:
            print(f"  > Mencoba Rule {rule['id']} untuk membuktikan: {current_goal}")
            
            # premises: daftar premis dari aturan
            premises = rule["if"]
            all_premises_proven = True

            # Membuktikan setiap premis (sub-goal) secara rekursif
            for premise in premises:
                print(f"    - Perlu membuktikan sub-goal: {premise}")
                if not solve(premise):
                    all_premises_proven = False
                    print(f"    - Gagal membuktikan sub-goal: {premise}")
                    break  # Gagal di premis ini, coba aturan lain
            
            if all_premises_proven:
                # Jika semua premis terbukti, goal ini terbukti
                # Tambahkan goal ke 'facts' (memoization) agar tidak dicek ulang
                facts.add(current_goal)
                trace_path.append(rule["id"])
                print(f"  > Sukses membuktikan: {current_goal} (via Rule {rule['id']})")
                return True
        
        # Basis 3: Sudah mencoba semua aturan relevan dan gagal
        return False

    print(f"--- Proses Backward Chaining ---")
    print(f"Tujuan (Goal): {goal}")
    
    # Memulai proses rekursif
    is_proven = solve(goal)
    
    print("--- Backward Chaining Selesai ---")
    if is_proven:
        print(f"Hasil: Goal '{goal}' BERHASIL dibuktikan.")
        trace_path.reverse()
        print(f"Alur Pembuktian (Rules): {' -> '.join(trace_path)}")
    else:
        print(f"Hasil: Goal '{goal}' GAGAL dibuktikan.")
    
    return is_proven

# --- MAIN EKSEKUSI ---
if __name__ == "__main__":
    
    # 1. Load Knowledge Base dari file JSON
    try:
        with open("rules.json", "r") as f:
            data = json.load(f)
            KB = data["rules"]
    except FileNotFoundError:
        print("Error: File 'rules.json' tidak ditemukan.")
        print("Pastikan Anda sudah menyimpan file JSON di direktori yang sama.")
        exit()
    except json.JSONDecodeError:
        print("Error: File 'rules.json' tidak valid.")
        exit()

    # 2. Definisikan Fakta Awal dan Goal
    FAKTA_AWAL = ["Mesin Mati Total", "Suara Klik saat Start", "Tidak ada Karat pada Terminal"]
    # Buat salinan fakta baru untuk BC
    facts_for_bc = set(FAKTA_AWAL) 
    GOAL = "Ganti Aki"
    
    # 3. Menjalankan Backward Chaining
    backward_chaining(KB, facts_for_bc, GOAL)