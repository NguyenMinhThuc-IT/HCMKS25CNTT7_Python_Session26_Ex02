from abc import ABC, abstractmethod

# --- 1. THIẾT KẾ LỚP CHA: KHUÔN MẪU TƯỚNG (ABSTRACT BASE CLASS) ---
class Hero(ABC):
    
    @abstractmethod
    def use_ultimate(self):
        """
        Phương thức trừu tượng: Ép buộc tất cả các lớp con (Hệ tướng)
        phải tự hiện thực hóa chiêu cuối của riêng mình.
        """
        pass


# --- 2. THIẾT KẾ CÁC LỚP CON (CONCRETE CLASSES) ---
class Mage(Hero):
    def use_ultimate(self):
        # Ghi đè (Override) chiêu cuối của Pháp Sư
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        # SỬA TẠI ĐÂY: Đổi tên từ stealth_kill thành use_ultimate theo đúng thiết kế
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# --- 3. KỊCH BẢN VẬN HÀNH TRẬN ĐẤU CHUẨN CHỈNH ---
if __name__ == "__main__":
    print("--- LOADING TRẬN ĐẤU ---")
    
    # Nếu Assassin quên ghi đè use_ultimate, dòng code dưới đây sẽ văng TypeError lập tức (Fail Fast!)
    team_heroes = [Mage(), Assassin()] 
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
    # Vòng lặp Đa hình (Polymorphism) vận hành an toàn
    for hero in team_heroes:
        hero.use_ultimate()