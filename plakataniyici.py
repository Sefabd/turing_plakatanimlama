class PlakaTaniyiciTM:
    def __init__(self, girdi):
        # Turing bandı: Girdi ve sonunda sonsuzluğu temsil eden bir Boşluk (B)
        self.tape = list(girdi) + ['B']
        self.head_position = 0
        self.state = 'q0'
        self.step_count = 1

    def print_step(self, read_sym, move_dir, next_state):
        tape_str = "".join(self.tape)
        
        # Kafanın bulunduğu pozisyonu görselleştirmek için
        head_indicator = [" "] * len(tape_str)
        if 0 <= self.head_position < len(head_indicator):
            head_indicator[self.head_position] = "^"
            
        print(f"--- Adım {self.step_count} ---")
        print(f"Mevcut Durum : {self.state}")
        print(f"Okunan Sembol: '{read_sym}'")
        print(f"Kafa Hareketi: {'Sağ (R)' if move_dir == 'R' else 'Sabit (S)'}")
        print(f"Bant         : {tape_str}")
        print(f"               {''.join(head_indicator)}")
        print(f"Sonraki Durum: {next_state}\n")

    def is_digit(self, char):
        return char in "0123456789"

    def is_upper_letter(self, char):
        # Sadece büyük harfler (Türkçe karakterleri dahil etmiyoruz, standart A-Z)
        return char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def run(self):
        print("Turing Makinesi Tanıyıcısı Başlıyor...\n")
        
        while self.state not in ['q_kabul', 'q_red']:
            # Kafa bant sınırları içindeyse karakteri oku, taştıysa Boşluk (B) oku
            if self.head_position < len(self.tape):
                read_sym = self.tape[self.head_position]
            else:
                read_sym = 'B'

            next_state = 'q_red'
            move_dir = 'R'

            # Durum geçiş mantığı 
            if self.state == 'q0':
                if self.is_digit(read_sym): next_state = 'q1'
                
            elif self.state == 'q1':
                if self.is_digit(read_sym): next_state = 'q2'
                
            elif self.state == 'q2':
                if self.is_upper_letter(read_sym): next_state = 'q3'
                
            elif self.state == 'q3':
                if self.is_upper_letter(read_sym): next_state = 'q4'
                
            elif self.state == 'q4':
                if self.is_digit(read_sym): next_state = 'q5'
                
            elif self.state == 'q5':
                if self.is_digit(read_sym): next_state = 'q6'
                
            elif self.state == 'q6':
                if self.is_digit(read_sym): next_state = 'q7'
                
            elif self.state == 'q7':
                # Bütün format uyduysa son karakterden sonra boşluk gelmelidir
                if read_sym == 'B':
                    next_state = 'q_kabul'
                    move_dir = 'S' # İşlem bitti, kafa sabit

            # Eğer beklenmeyen bir durum varsa RED durumuna gider ve kafa durur
            if next_state == 'q_red':
                move_dir = 'S'

            # Adımı ekrana yazdır
            self.print_step(read_sym, move_dir, next_state)

            # Değişkenleri güncelle
            self.state = next_state
            if move_dir == 'R':
                self.head_position += 1
                
            self.step_count += 1

        # Final Kararı
        print("=" * 30)
        if self.state == 'q_kabul':
            print("SONUÇ: KABUL (Geçerli Plaka Formatı)")
        else:
            print("SONUÇ: RED (Geçersiz Format)")
        print("=" * 30)


def main():
    print("--- Turing Makinesi Plaka Tanıyıcı (NNLLNNN) ---")
    girdi = input("Lütfen kontrol edilecek plaka bilgisini giriniz (Örn: 55AB123): ").strip()
    
    tm = PlakaTaniyiciTM(girdi)
    tm.run()

if __name__ == "__main__":
    main()