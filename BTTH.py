while True:
    while True:
        number_of_employees = int(input("Nhập số lượng nhân viên: "))
        if number_of_employees >= 0:
            break
        print("Nhập sai, số lượng phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")

    for i in range(1, number_of_employees + 1):
        print(f"\n--- Nhân viên thứ {i} ---")
        name = input("Nhập tên nhân viên: ")

        while True:
            work_days = int(input("Nhập số ngày làm: "))
            if work_days >= 0: 
                print("Số ngày nhập đã đúng!")
                break
            else:
                print("Vui lòng nhập lại số ngày làm (phải lớn hơn hoặc bằng 0)!")

        print(f"\nThông tin nhân viên:")
        print(f"Tên: {name}")
        print(f"Số ngày đi làm: {work_days}")
        
        if work_days < 20:
            print("Đánh giá: Cần cải thiện chuyên cần!")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt!")
        print("-" * 20)

    continue_program = input("\nBạn có muốn tiếp tục chương trình cho đợt nhập mới? (y/n): ").lower()
    if continue_program == "n":
        print("Đã thoát chương trình!")
        break