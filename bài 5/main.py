"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def _view_latest(feed):
    k_text = input("Số thông báo: ")
    items = latest(feed, k_text)
    for idx, content in enumerate(items, start=1):
        print(f"{idx}. {content}")


def _add_notice(feed):
    text = input("Nội dung: ")
    added = push(feed, text)
    print(f"Đã thêm. Có {feed.size} thông báo.")


def _view_at_index(feed):
    i_text = input("Thứ tự: ")
    content = notice_at(feed, i_text)
    print(content)


def _print_bench_table(rows):
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, ms_list, ms_ll in rows:
        print(f"{n} | {ms_list:.2f} | {ms_ll:.2f}")


def _benchmark_menu():
    print("1. Thêm vào đầu  2. Đọc theo vị trí")
    sub = input("Chọn phép đo: ").strip()
    if sub == "1":
        _print_bench_table(bench_front(FRONT_SIZES))
    elif sub == "2":
        _print_bench_table(bench_index(INDEX_SIZES, probes=200))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                _view_latest(feed)
            elif choice == "2":
                _add_notice(feed)
            elif choice == "3":
                _view_at_index(feed)
            elif choice == "4":
                _benchmark_menu()
            elif choice == "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
