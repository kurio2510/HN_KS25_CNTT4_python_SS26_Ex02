# (1) Phân tích lỗi ngắn gọn
# Câu 1: Vòng lặp thể hiện Polymorphism như thế nào?
# for hero in team_heroes:
# hero.use_ultimate()
# Vòng lặp không cần biết hero là Mage hay Assassin,
# chỉ cần đối tượng có phương thức use_ultimate()
# Mỗi lớp sẽ tự thực hiện hành vi riêng của mình khi phương thức được gọi

# Câu 2: Lỗi NotImplementedError xuất hiện khi nào?
# Lỗi chỉ xảy ra khi chương trình chạy đến:
# hero.use_ultimate()
# với đối tượng Assassin.
# Việc báo lỗi muộn như vậy rất nguy hiểm vì trận đấu đã tải thành công, 
# nhưng lại bị crash giữa lúc giao tranh, gây trải nghiệm xấu cho người chơi

# Câu 3: Nếu dùng ABC và @abstractmethod thì lỗi xảy ra khi nào?
# Lỗi xảy ra ngay lúc khởi tạo:
# Assassin()
# tức là ở giai đoạn loading trận đấu, trước khi giao tranh bắt đầu.

# Câu 4: Fail Fast được thể hiện như thế nào?
# ABC kiểm tra các phương thức bắt buộc ngay khi tạo đối tượng
# Nếu lớp con chưa cài đặt đầy đủ, chương trình báo lỗi ngay lập tức 
# thay vì chờ đến lúc chạy chức năng mới phát hiện lỗi

# (2) Refactoring
from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()