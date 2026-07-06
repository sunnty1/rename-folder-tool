import os
import sys
import shutil
import logging
import re
from datetime import datetime
import pandas as pd
from colorama import init, Fore, Style

# Renkli konsol çıktısı için colorama'yı başlat
init(autoreset=True)

# Loglama ayarları
LOG_FILE = "dosya_islemleri.log"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def print_info(msg):
    print(Fore.CYAN + "[BİLGİ] " + Style.RESET_ALL + msg)

def print_success(msg):
    print(Fore.GREEN + "[BAŞARILI] " + Style.RESET_ALL + msg)

def print_warning(msg):
    print(Fore.YELLOW + "[UYARI] " + Style.RESET_ALL + msg)

def print_error(msg):
    print(Fore.RED + "[HATA] " + Style.RESET_ALL + msg)

class FileOrganizer:
    def __init__(self, target_dir, excel_path=None):
        self.target_dir = target_dir
        self.excel_path = excel_path
        self.rename_map = {}
        self.operations = [] # Yapılacak işlemler listesi

    def load_excel_mapping(self):
        """Excel dosyasından 'Eski İsim' ve 'Yeni İsim' sütunlarını okur."""
        if not self.excel_path or not os.path.exists(self.excel_path):
            print_warning("Excel dosyası bulunamadı veya belirtilmedi. Sadece temizleme ve organize etme işlemi yapılacak.")
            return

        try:
            df = pd.read_excel(self.excel_path)
            if 'Eski İsim' in df.columns and 'Yeni İsim' in df.columns:
                # NaN değerleri temizle ve sözlüğe çevir
                df = df.dropna(subset=['Eski İsim', 'Yeni İsim'])
                for index, row in df.iterrows():
                    self.rename_map[str(row['Eski İsim']).strip()] = str(row['Yeni İsim']).strip()
                print_success(f"Excel'den {len(self.rename_map)} adet isim eşleşmesi yüklendi.")
            else:
                print_error("Excel dosyasında 'Eski İsim' ve 'Yeni İsim' sütunları bulunamadı.")
        except Exception as e:
            print_error(f"Excel okunurken hata oluştu: {e}")
            logging.error(f"Excel okuma hatası: {e}")

    def clean_filename(self, filename):
        """Dosya adındaki Türkçe ve özel karakterleri temizler."""
        # Türkçe karakterleri dönüştür
        tr_chars = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
        clean_name = filename.translate(tr_chars)
        
        # Geçersiz dosya sistemi karakterlerini ve gereksiz boşlukları temizle
        clean_name = re.sub(r'[\\/*?:"<>|]', "", clean_name)
        clean_name = re.sub(r'\s+', "_", clean_name)
        return clean_name

    def get_file_category(self, filename):
        """Dosya uzantısına göre kategori klasörü belirler."""
        ext = os.path.splitext(filename)[1].lower()
        categories = {
            'Gorseller': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            'Belgeler': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt', '.pptx'],
            'Videolar': ['.mp4', '.mkv', '.avi', '.mov'],
            'Sesler': ['.mp3', '.wav', '.ogg'],
            'Arsivler': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Kodlar': ['.py', '.js', '.html', '.css', '.cpp', '.java']
        }
        
        for category, extensions in categories.items():
            if ext in extensions:
                return category
        return "Diger"

    def prepare_operations(self):
        """Hangi dosyanın nereye taşınacağını ve nasıl adlandırılacağını hesaplar."""
        if not os.path.exists(self.target_dir):
            print_error("Belirtilen klasör bulunamadı!")
            sys.exit(1)

        print_info("Dosyalar taranıyor ve işlemler planlanıyor...")
        
        for filename in os.listdir(self.target_dir):
            file_path = os.path.join(self.target_dir, filename)
            
            # Alt klasörleri atla, sadece dosyalarla ilgilen
            if not os.path.isfile(file_path):
                continue

            name, ext = os.path.splitext(filename)
            new_name = name

            # 1. Excel'de eşleşme var mı kontrol et
            if filename in self.rename_map:
                new_name = os.path.splitext(self.rename_map[filename])[0]
            elif name in self.rename_map:
                new_name = self.rename_map[name]

            # 2. Özel karakterleri temizle
            cleaned_name = self.clean_filename(new_name) + ext
            
            # 3. Kategori belirle (Klasörleme için)
            category = self.get_file_category(cleaned_name)
            dest_dir = os.path.join(self.target_dir, category)
            dest_path = os.path.join(dest_dir, cleaned_name)

            # Eğer isim veya konum değişiyorsa listeye ekle
            if file_path != dest_path:
                self.operations.append({
                    'old_path': file_path,
                    'new_path': dest_path,
                    'old_name': filename,
                    'new_name': cleaned_name,
                    'category': category
                })

    def show_preview(self):
        """Yapılacak işlemleri konsolda gösterir ve onay ister."""
        if not self.operations:
            print_info("Yapılacak herhangi bir isim değişikliği veya taşıma işlemi bulunamadı.")
            return False

        print("\n" + "="*60)
        print(Fore.MAGENTA + Style.BRIGHT + "ÖNİZLEME: Yapılacak İşlemler Tablosu")
        print("="*60)
        
        for idx, op in enumerate(self.operations, 1):
            print(Fore.YELLOW + f"{idx}. " + Style.RESET_ALL + f"{op['old_name']} " + 
                  Fore.CYAN + "--> " + Style.RESET_ALL + f"[{op['category']}] / {op['new_name']}")
        
        print("="*60)
        
        while True:
            choice = input(Fore.YELLOW + "\nYukarıdaki işlemler gerçekleştirilsin mi? (E/H): " + Style.RESET_ALL).strip().lower()
            if choice == 'e':
                return True
            elif choice == 'h':
                print_info("İşlem kullanıcı tarafından iptal edildi.")
                return False
            else:
                print_error("Lütfen sadece 'E' (Evet) veya 'H' (Hayır) giriniz.")

    def execute_operations(self):
        """Onaylanan taşıma ve yeniden adlandırma işlemlerini gerçekleştirir."""
        print_info("İşlemler başlatılıyor...")
        success_count = 0
        error_count = 0

        for op in self.operations:
            try:
                # Hedef klasör yoksa oluştur
                dest_dir = os.path.dirname(op['new_path'])
                if not os.path.exists(dest_dir):
                    os.makedirs(dest_dir)

                # Çakışma kontrolü (Hedefte aynı isimde dosya varsa sonuna zaman damgası ekle)
                final_dest_path = op['new_path']
                if os.path.exists(final_dest_path):
                    name, ext = os.path.splitext(op['new_name'])
                    timestamp = datetime.now().strftime("%H%M%S")
                    final_dest_path = os.path.join(dest_dir, f"{name}_{timestamp}{ext}")
                    print_warning(f"İsim çakışması önlendi: {op['new_name']} -> {os.path.basename(final_dest_path)}")

                # Dosyayı taşı / Yeniden adlandır
                shutil.move(op['old_path'], final_dest_path)
                logging.info(f"BAŞARILI: '{op['old_path']}' -> '{final_dest_path}'")
                success_count += 1

            except Exception as e:
                print_error(f"Hata oluştu ({op['old_name']}): {e}")
                logging.error(f"HATA: '{op['old_path']}' taşınamadı. Detay: {e}")
                error_count += 1

        print("\n" + "="*60)
        print_success(f"İşlem Tamamlandı! Başarılı: {success_count}, Hatalı: {error_count}")
        print_info(f"Detaylı log kayıtları '{LOG_FILE}' dosyasına kaydedildi.")
        print("="*60)

def main():
    print(Fore.GREEN + Style.BRIGHT + """
    =================================================
    TOPLU DOSYA İSİM DEĞİŞTİRİCİ + ORGANİZER
    =================================================
    """)
    
    # Kullanıcıdan klasör yolunu al
    target_folder = input(Fore.CYAN + "Düzenlenecek klasörün tam yolunu girin: " + Style.RESET_ALL).strip()
    
    # Kullanıcıdan Excel yolunu al (Opsiyonel)
    excel_file = input(Fore.CYAN + "Excel dosyasının tam yolunu girin (Yoksa boş bırakıp Enter'a basın): " + Style.RESET_ALL).strip()
    if not excel_file:
        excel_file = None

    # Sınıfı başlat ve işlemleri sırayla çalıştır
    organizer = FileOrganizer(target_folder, excel_file)
    organizer.load_excel_mapping()
    organizer.prepare_operations()
    
    # Önizleme ve yürütme
    if organizer.show_preview():
        organizer.execute_operations()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
        print_warning("Program kullanıcı tarafından sonlandırıldı.")
        sys.exit(0)
    except Exception as e:
        print_error(f"Beklenmeyen bir hata oluştu: {e}")
        logging.critical(f"Kritik Hata: {e}")
        sys.exit(1)