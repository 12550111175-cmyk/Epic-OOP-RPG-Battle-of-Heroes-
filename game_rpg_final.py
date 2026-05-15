# ============================================================
# FILE: game_rpg_final.py
# DESKRIPSI: Implementasi OOP (Inheritance, Super, Subtyping)
# MAHASISWA: M. HASNUL ABDY IRMAN (Teknik Informatika)
# ============================================================

import sys

# 1. INHERITANCE: 'Entitas' adalah Parent Class untuk semua makhluk
class Entitas:
    def __init__(self, nama, hp, attack):
        self.nama = nama
        self.hp = hp
        self.max_hp = hp
        self.attack = attack

    def is_alive(self):
        return self.hp > 0

    def terima_damage(self, damage):
        self.hp -= damage
        if self.hp < 0: self.hp = 0

# 1. INHERITANCE: 'Pahlawan' mewarisi 'Entitas'
class Pahlawan(Entitas):
    def __init__(self, nama, hp, attack, mana, nama_skill, damage_skill, mana_cost, cooldown_req):
        # 2. SUPER FUNCTION: Menginisialisasi data dasar dari Entitas
        super().__init__(nama, hp, attack)
        self.mana = mana
        self.max_mana = mana
        self.nama_skill = nama_skill
        self.damage_skill = damage_skill
        self.mana_cost = mana_cost
        self.cooldown_req = cooldown_req
        self.attack_count = 0  # Untuk syarat penggunaan skill
        self.mana_regen_count = 0 # Untuk syarat +1 mana

    def tambah_progres_aksi(self):
        """Logika otomatis: +1 Mana setiap 2 kali menyerang (Basic/Skill)"""
        self.attack_count += 1
        self.mana_regen_count += 1
        if self.mana_regen_count >= 2:
            self.mana = min(self.max_mana, self.mana + 1)
            print(f"   >>> BONUS: {self.nama} mendapatkan 1 Mana!")
            self.mana_regen_count = 0

    def basic_attack(self, target):
        print(f"\n[ SERANG ] {self.nama} memukul {target.nama}!")
        target.terima_damage(self.attack)
        self.tambah_progres_aksi()

    def gunakan_skill(self, target):
        if self.mana >= self.mana_cost and self.attack_count >= self.cooldown_req:
            print(f"\n[ SKILL ] {self.nama} mengeluarkan {self.nama_skill} ke {target.nama}!")
            target.terima_damage(self.damage_skill)
            self.mana -= self.mana_cost
            self.attack_count = 0 # Reset cooldown
            self.tambah_progres_aksi()
            return True
        else:
            print(f"\n[ GAGAL ] Mana tidak cukup atau butuh {self.cooldown_req}x serangan biasa dulu!")
            return False

# 1. INHERITANCE: Subclass spesifik untuk masing-masing Pahlawan
class Warrior(Pahlawan):
    def __init__(self):
        super().__init__("Warrior", 780, 50, 10, "Slash", 120, 2, 2)

class Mage(Pahlawan):
    def __init__(self):
        super().__init__("Mage", 500, 25, 15, "Fireball", 250, 3, 1) # HP dinaikkan sedikit agar balance

class Marksman(Pahlawan):
    def __init__(self):
        super().__init__("Marksman", 520, 80, 5, "Rain Arrow", 150, 1, 3) # HP disesuaikan agar balance

# Monster juga mewarisi Entitas
class Monster(Entitas):
    def __init__(self, nama, hp, attack):
        super().__init__(nama, hp, attack)

# --- SISTEM LOGIKA GAME ---

def tampilkan_status(p, m):
    print("\n" + "="*40)
    print(f"{p.nama.upper():<15} HP: {p.hp}/{p.max_hp} | Mana: {p.mana}")
    print(f"{m.nama.upper():<15} HP: {m.hp}/{m.max_hp}")
    print("="*40)

# 3. SUBTYPING: Fungsi ini menerima tipe 'Pahlawan' dan 'Monster' umum
# Ini memungkinkan pergantian karakter dan monster tanpa mengubah kode fungsi
def mulai_duel(player: Pahlawan, lawan: Monster):
    print(f"\n!!! MONSTER {lawan.nama.upper()} MUNCUL !!!")
    
    while player.is_alive() and lawan.is_alive():
        tampilkan_status(player, lawan)
        print(f"Aksi {player.nama}:")
        print(f"1. Serang Biasa (Dmg: {player.attack})")
        print(f"2. Skill: {player.nama_skill} (Dmg: {player.damage_skill}, Mana: {player.mana_cost})")
        
        pilihan = input("Pilih aksi (1/2): ")
        
        if pilihan == "1":
            player.basic_attack(lawan)
        elif pilihan == "2":
            if not player.gunakan_skill(lawan):
                continue
        else:
            print("Pilihan tidak valid!")
            continue

        # Giliran Monster menyerang jika masih hidup
        if lawan.is_alive():
            print(f"{lawan.nama} menyerang balik!")
            player.terima_damage(lawan.attack)
            print(f"   >>> {player.nama} terkena {lawan.attack} damage!")
        
        if not player.is_alive():
            print(f"\n[ KALAH ] {player.nama} tewas di tangan {lawan.nama}...")
            return False

    print(f"\n[ MENANG ] {lawan.nama} hancur!")
    return True

def main():
    print("=== TUGAS 03.1: RPG INHERITANCE ===")
    print("Pilih Karaktermu:")
    print("1. Warrior  (HP: 780, ATK: 50, Mana: 10)")
    print("2. Mage     (HP: 500, ATK: 25, Mana: 15)")
    print("3. Marksman (HP: 520, ATK: 80, Mana: 5)")
    
    pilih = input("Masukkan angka (1/2/3): ")
    if pilih == "1": hero = Warrior()
    elif pilih == "2": hero = Mage()
    elif pilih == "3": hero = Marksman()
    else: 
        print("Pilihan tidak ada, otomatis memilih Warrior.")
        hero = Warrior()

    # Urutan Monster sesuai rencana (Orc dinaikkan ATK-nya agar menantang)
    list_monster = [
        Monster("Slime", 300, 20),
        Monster("Goblin", 500, 25),
        Monster("Orc", 1000, 35) 
    ]

    for monster in list_monster:
        if not mulai_duel(hero, monster):
            print("\n=== GAME OVER ===")
            sys.exit()

    print("\n" + "*"*30)
    print(" SELAMAT! KAMU MENANG BESAR! ")
    print("*"*30)

if __name__ == "__main__":
    main()