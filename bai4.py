'''
Phan tich Input / Output

Input:
- branch_count:
    So luong chi nhanh can kiem tra (kieu so nguyen - int)

- student_count:
    So luong hoc vien di hoc cua tung lop (kieu so nguyen - int)

Output:
- Thong bao loi neu nhap so hoc vien am
- Thong bao bo qua neu lop vang toan bo (bang 0)
- Trang thai danh gia cua lop:
    + "Lop hoc on dinh"
    + "Lop can duoc nhac nho theo doi"

De xuat giai phap:

- Su dung vong lap:
    + for ben ngoai -> duyet qua tung chi nhanh
    + for ben trong -> duyet qua 2 lop hoc
    + while True -> bat nguoi dung nhap lai neu du lieu khong hop le

- Su dung cau truc dieu kien if / elif / else:
    + student_count < 0:
        Bao loi nhap lai

    + student_count == 0:
        Lop vang toan bo

    + student_count >= 20:
        Lop hoc on dinh

    + Nguoc lai:
        Lop can duoc nhac nho theo doi
'''

branch_count = int(input("Nhap so luong chi nhanh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhanh {branch}:")

    for classroom in range(1, 3):

        while True:

            student_count = int(
                input(f"Nhap so hoc vien di hoc cua lop {classroom}: ")
            )

            if student_count < 0:
                print("So hoc vien khong hop le. Vui long nhap lai.")

            else:
                break

        if student_count == 0:
            print("Lop vang toan bo. Bo qua kiem tra trang thai.")

        elif student_count >= 20:
            print(f"Chi nhanh {branch} - Lop {classroom}: Lop hoc on dinh")

        else:
            print(f"Chi nhanh {branch} - Lop {classroom}: Lop can duoc nhac nho theo doi")
