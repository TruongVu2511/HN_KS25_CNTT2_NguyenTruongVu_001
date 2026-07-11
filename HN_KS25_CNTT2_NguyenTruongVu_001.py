from tabulate import tabulate

class Player:
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0
        self.performance_type = 0
        self.calculate_average()
        self.classify_performance()
        
    def calculate_average(self):
        self.average_score = self.speed_score*0.3 + self.technique_score*0.4 + self.goal_score*0.3
        
    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Dự bị yếu"
        elif self.average_score >= 5 and self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score >= 6.5 and self.average_score < 8:
            self.performance_type = "Tốt"
        else :
            self.performance_type = "Ngôi sao"
            
class PlayerManager:
    def __init__(self):
        self.players = []
        
    def duplicate_id(self, id):
        for index, player in enumerate(self.players):
            if id == player["id"]:
                return index
            return -1
        
    def validate_score(self, score):
        while True:
            if score < 0 and score > 10:
                print("Điểm phải từ 0 đến 10")
                return
            break
        
    def show_all(self):
        if not self.players :
            print("Danh sách cầu thủ đang rỗng!")
            return
        headers = ["Mã cầu thủ","Họ tên", "Tốc độ", "Kỹ thuật", "Ghi bàn", "Điểm phong độ", "Phân loại"]
        table = []
        for player in self.players:
            table.append([player.id, player.name, player.speed_score, player.technique_score , player.goal_score , player.average_score, player.performance_type])
        tabulate(table, headers= headers, tablefmt="grid")

    def add_player(self):
        while True:
            id_player = input("Nhập mã cầu thủ : ").strip().upper()
            if not id_player:
                print("Mã cầu thủ không được rỗng")
                continue
            if self.duplicate_id(id_player) != -1:
                print("Mã cầu thủ không được trùng!")
                continue
            break
        
        while True:
            name_player = input("Nhập tên cầu thủ: ")
            if not name_player:
                print("Tên cầu thủ không được rỗng")
                continue
            break
        
        while True:
            try:
                speed_score = int(input("Nhập điểm tốc độ : "))
                technique_score = int(input("Nhập điểm kỹ thuật : "))
                goal_score = int(input("Nhập điểm ghi bàn : "))
                self.validate_score(speed_score)
                self.validate_score(technique_score)
                self.validate_score(goal_score)
                break
            except ValueError:
                print("Điểm không hợp lệ")
                continue
            
        player = Player(id_player, name_player, speed_score, technique_score, goal_score)
        self.players.append(player)
        print("Thêm cầu thủ thành công!")
        
    def update_player(self):
        while True:
            update_id = input("Nhập mã cầu thủ cần cập nhật : ").strip().upper()
            index = self.duplicate_id(update_id)
            if index == -1:
                print("Không tìm thấy cầu thủ cần cập nhật")
                continue
            break
        
        player = self.players[index]
        
        while True:
            try:
                player.speed_score = int(input("Nhập điểm tốc độ mới : "))
                player.technique_score = int(input("Nhập điểm kỹ thuật mới : "))
                player.goal_score = int(input("Nhập điểm ghi bàn mới : "))
                self.validate_score(player.speed_score)
                self.validate_score(player.technique_score)
                self.validate_score(player.goal_score)
                break
            except ValueError:
                print("Điểm không hợp lệ")
                continue
            
        Player.calculate_average()
        Player.classify_performance()
        print("Cập nhật cầu thủ thành công!")
        
    def delete_player(self):
        while True:
            delete_id = input("Nhập mã cầu thủ muốn xóa: ").strip().upper()
            index = self.duplicate_id(delete_id)
            if index == -1:
                print("Không tìm thấy cầu thủ cần xóa!")
                continue
            break
        
        confirm = input("Bạn có chắc muốn xóa cầu thủ này không? (Y/N): ")
        if confirm.upper() == "Y":
            self.players.pop(index)
            print("Xóa cầu thủ thành công!")
        elif confirm.upper() == "N":
            print("Đang hủy thao tác xóa")
        else:
            print("Bạn chưa nhập đúng!")
            
    def search_player(self):
        search_name = input("Nhập tên cần tìm kiếm").strip().upper()
        table = []
        for player in self.players:
            if search_name.upper() in player.name.upper():
                table.append(player.id, player.name, player.speed_score, player.technique_score, player.goal_score, player.average_score, player.performance_type)
        if not table:
            print("Không tìm thấy cầu thủ phù hợp!") 
    
def show_menu():
    print("""
================ MENU ================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
=====================================
 """)
    

def main():
    manage = PlayerManager()
    while True:
        show_menu()
        while True:
            try:
                choice = int(input("Nhập lựa chọn của bạn : "))
                break
            except ValueError:
                print("Lựa chọn không hợp lệ!")
                continue
            
        match choice:
            case 1:
                manage.show_all()
            case 2:
                manage.add_player()
            case 3:
                manage.update_player()
            case 4:
                manage.delete_player()
            case 5:
                manage.search_player()
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn phải từ 1-6")
                break
            
            
if __name__ == "__main__":
    main()