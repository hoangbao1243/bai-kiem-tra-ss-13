list = []
next_id = 101


while True:
    print("""  
            -----QUAN LY NHAN SU - STAFF NANAGE-----
            1.Them nhan vien moi
            2.Danh sach nhan vien
            3.Tim kiem nhan vien theo ma
            4.Xoa nhan vien khoi he thong
            5.Thoat chuong trinh.

""")
    
    choice = input(" Moi ban nhap lua chon: ")
    match choice:
        case "1":
            staff = input("Nhap ten nhan vien: ").strip()

            while staff == 0:
                staff = input("Ten khong duoc de trong, nhap lai: ").strip()

            salary = input("Nhap luong: ")

            while not salary.replace(".", "", 1).isdigit() or float(salary) <= 0:
                salary = input("Luong phai > 0, nhap lai: ")

            list.append({
                "id": next_id,
                "name": staff,
                "salary": float(salary)
            })
            
            print(f"Them nhan vien thanh cong ID la: {next_id}")
            next_id +=1


        case 2:
                if len(list) == 0:
                    print("Chua co du lieu nhan su")
                else:
                    print("{:<10}{:<25}{:<15}".format("ID"    |   "Ten Nhan Su"   |   "Muc Luong"))
                    print("-" * 50)

                for i in list:
                    print("{:<10}{:<25}{:<15}".format(
                        i["id"],
                        i["name"],
                        i["salary"]
                    ))
                     
                    
        case 5:
            print("Ket thuc chuong trinh, hen gap lai")
            break

        case _:
            print("Lua chon khong hop le!")