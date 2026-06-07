import sys

raw_logs = []
processed_logs = []

def clean_and_input_logs():
    global raw_logs
    print("\n--- NẠP DỮ LIỆU LOG ---")
    user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    if not user_input.strip():
        print("Dữ liệu nhập vào trống.")
        return

    trash_chars = "!@#$"
    translation_table = str.maketrans("", "", trash_chars)
    cleaned_input = user_input.translate(translation_table)
    raw_logs = [log.strip() for log in cleaned_input.split(";") if log.strip()]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_warning_logs():
    global raw_logs, processed_logs

    if not raw_logs:
        print(
            "\n[CẢNH BÁO] Chưa có dữ liệu log, vui lòng thực hiện chức năng 1."
        )
        return

    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    print("\n--- LỌC CẢNH BÁO ---")
    if not processed_logs:
        print("Không tìm thấy cảnh báo mức độ ERROR hoặc CRITICAL nào.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")


def mask_ip_addresses():
    """Mã hóa 2 dải số cuối của địa chỉ IP (ví dụ: 192.168.1.1 -> 192.168.*.*)

    trong danh sách processed_logs.

    Returns:
        list: Danh sách các log đã được che giấu IP.
    """
    global processed_logs

    if not processed_logs:
        if not raw_logs:
            print(
                "\n[CẢNH BÁO] Chưa có dữ liệu log, vui lòng thực hiện chức năng 1."
            )
        else:
            print(
                "\n[CẢNH BÁO] Danh sách cảnh báo rỗng. Vui lòng chạy Chức năng 2 trước."
            )
        return []

    masked_report = []

    for log in processed_logs:
        words = log.split()
        masked_words = []

        for word in words:
            parts = word.split(".")
            if len(parts) == 4 and all(p.isdigit() for p in parts):
                masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                masked_words.append(masked_ip)
            else:
                masked_words.append(word)
        masked_report.append(" ".join(masked_words))

    print("\n--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for index, log in enumerate(masked_report, 1):
        print(f"{index}. {log}")

    return masked_report


def exit_system():
    """Hiển thị thông báo kết thúc và thoát chương trình an toàn."""
    print("\n=================================================")
    print("Hệ thống đang đóng. Tạm biệt!")
    print("=================================================")
    sys.exit(0)


def main_menu():
    """Điều hướng luồng điều khiển của giao diện dòng lệnh (CLI)."""
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            clean_and_input_logs()
        elif choice == "2":
            filter_warning_logs()
        elif choice == "3":
            mask_ip_addresses()
        elif choice == "4":
            exit_system()
        else:
            print("Chức năng không hợp lệ! Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main_menu()