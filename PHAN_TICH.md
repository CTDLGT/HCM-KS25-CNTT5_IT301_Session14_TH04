# Bản tham khảo có hỗ trợ AI

Đề quy định AI-0. Hãy tự làm theo quy định của giảng viên; bản này dùng để đối chiếu khi học.

# Phân tích và thiết kế soát vé Lotte Cinema

## 1. Input và output

| Chức năng | Đầu vào | Kết quả và lỗi |
|---|---|---|
| Quét | Mã vé, dict vé, set đã quét | Trả ghế và thêm mã vào set. Vé lạ hoặc đã hoàn báo không thuộc suất chiếu; quét lại báo mã và ghế. |
| Hoàn | Mã vé | Trả ghế, xóa vé chưa quét. Vé đã quét báo không hoàn được; vé lạ báo không thuộc suất. |
| Thống kê | 1 hoặc 2 | In số đã vào trên tổng vé hoặc danh sách vé chưa vào theo thứ tự bán. Danh sách rỗng in không có. |
| Thoát | 4 | In số khách đã vào. Menu sai yêu cầu nhập lại. |

## 2. Luồng chương trình

1. Tạo dict vé và set rỗng. Hiển thị menu.
2. Chuẩn hóa mã bằng strip và upper. Kiểm tra có vé trong dict.
3. Quét thì kiểm tra set, thêm khi chưa quét. Hoàn thì kiểm tra set, xóa khỏi dict khi chưa quét.
4. Thống kê dùng kích thước hai tập dữ liệu và duyệt dict để lấy mã chưa có trong set.
5. Bắt lỗi ở menu và tiếp tục.

## 3. Sau từng thao tác mẫu

| Thao tác | scanned | Số vé | Kết quả |
|---|---|---:|---|
| Ban đầu | rỗng | 8 | Chưa có khách |
| Quét LT1001 | LT1001 | 8 | F07 |
| Quét lt1001 | LT1001 | 8 | Đã quét, F07 |
| Quét LT2001 | LT1001 | 8 | Không thuộc suất |
| Quét lt1003 | LT1001, LT1003 | 8 | G01 |
| Hoàn LT1005 | LT1001, LT1003 | 7 | H10 |
| Hoàn LT1003 | LT1001, LT1003 | 7 | Không hoàn được |

## 4. Dict, set và Big-O

Dict ánh xạ mã sang ghế và giữ thứ tự bán. Set cho biết mã đã quét với thời gian trung bình O(1). Scan và refund trung bình O(1). not_arrived duyệt toàn bộ vé O(n), lưu tối đa O(n) kết quả.

## Kiểm tra đã chạy

Lệnh `python -X utf8 kiem_tra.py` cho kết quả 5/5 mục đạt trên Python 3.12.9. Bộ kiểm tra giảng viên gồm kiểm tra hàm, dữ liệu sai, hiệu năng và chạy menu với chuỗi nhập mẫu. Cần bật UTF-8 trên Windows khi in tiếng Việt.

### Đối chiếu dữ liệu mẫu

- Quét " lt1001 " mong đợi F07, thực tế F07.
- Quét lại LT1001, quét LT2001 và hoàn LT1001 đều bị từ chối như mong đợi.
- Hoàn lt1005 mong đợi H10, thực tế H10. Thống kê sau đó là Đã vào 1/7 khách, danh sách chưa vào có 6 vé.
