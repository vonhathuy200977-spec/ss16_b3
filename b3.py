patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Viem Hong"]
]

def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value) == 0:
            print ("Không được để trống!")
        else:
            return value.strip()

def show_patients():
    if len(patients) == 0:
        print ("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print ("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for i, value in enumerate(patients, start=1 ):
            print (f"{i}. Mã: {value[0]} | Tên: {value[1]} | Giới tính: {value[2]} | Bệnh: {value[3]}")


def check_duplicate_id(prompt):
    id_list = [p[0] for p in patients]
    while True:
        value = check_space(prompt).strip().upper()
        if value in id_list:
            print ("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        else:
            return value

def check_gender(prompt):  
    while True:
        value = check_space(prompt).strip()
        if value == "nam":
            return True
        elif value == "Nu":
            return False
        else:
            print ("Giới tính không hợp lệ, vui lòng nhập lại!")

def add_patient():
    print ("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    id_patient = check_duplicate_id("Nhập mã bệnh nhân: ")
    patient_name = check_space("Nhập tên bệnh nhân: ")
    gender_input = check_gender("Nhập giới tính Nam/Nu: ")
    ill_diagnosis = check_space("Nhập chẩn đoán bệnh: ")
    if gender_input == True:
        gender_result = "Nam"
    else:
        gender_result = "Nu"
    new_patient = [id_patient.strip().upper(), patient_name.strip().title(), gender_result, ill_diagnosis.strip().title()]
    patients.append(new_patient)
    print ("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis():
    if len(patients) == 0:
        print ("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        flag = False
        id_update = check_space("Nhập mã bệnh nhân cần cập nhật: ")
        for p in patients:
            if id_update.strip().upper() == p[0]:
                flag = True
                print (f"Tìm thấy bệnh nhân: {p[1]}")
                print (f"Chẩn đoán hiện tại: {p[3]}")
                new_diagnosis = check_space("Nhập chẩn đoán mới: ")
                p[3] = new_diagnosis.strip().title()
                print("Cập nhật chẩn đoán bệnh thành công!")
                break
        if flag == False:
            print (f"Không tìm thấy hồ sơ mang mã {id_update.strip().upper()}")


def search_by_disease():
    flag = False
    count_patient = 0
    if len(patients) == 0:
        print ("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print ("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
        key_word = check_space("Nhập từ khóa tên bệnh: ")
        print ("Kết quả tìm kiếm:")
        for i, value in enumerate (patients, start=1):
            if key_word.lower() in value[3].lower():
                flag = True
                print (f"{i}. Mã: {value[0]} | Tên: {value[1]} | Giới tính: {value[2]} | Bệnh: {value[3]}")
                count_patient += 1

        if flag == True:
            print (f"Có tổng cộng {count_patient} bệnh nhân mắc bệnh liên quan đến '{key_word}'.")
        else:
            print ("Không tìm thấy bệnh nhân nào phù hợp.")
            print ("Có tổng cộng 0 bệnh nhân mắc bệnh liên quan đến 'tim'.")


def main():
    while True:
        print (""" 
            ===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
        1. Hiển thị danh sách bệnh nhân
        2. Tiếp nhận bệnh nhân mới
        3. Cập nhật chẩn đoán bệnh theo mã BN
        4. Tìm kiếm và thống kê theo tên bệnh
        5. Thoát chương trình
        ===========================================""")
        choice = input ("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                show_patients()
            case "2":
                add_patient()
            case "3":
                update_diagnosis()
            case "4":
                search_by_disease()
            case "5":
                print ("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")

main()