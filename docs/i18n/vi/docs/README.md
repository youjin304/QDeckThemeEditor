# Trình chỉnh sửa chủ đề QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Polski](../../pl/docs/README.md)

> Bản dịch máy. Xem bản gốc tiếng Trung.

Định dạng chủ đề v1 cho QDeck 5.36.9 trở lên. Trình chỉnh sửa chạy độc lập và có thể đóng sau khi hoàn thành.

![biên tập chủ đề](../../../preview.png)

## Lần đầu làm

1. Chạy QDeckThemeEditor.exe và chọn "Lấy màu từ hình ảnh" hoặc nhấp vào một bộ cài đặt trước. Có sẵn ở định dạng PNG, JPG, BMP, lên tới 32 triệu pixel. Hình ảnh chỉ được tô màu cục bộ và hình ảnh gốc sẽ không được ghi vào chủ đề.
2. Chuyển đổi chế độ xem trước sáng và tối. Việc chọn màu chính sẽ tạo lại hai bộ màu khớp. Nên quyết định màu chính trước rồi mới điều chỉnh các màu riêng biệt. Cả hai chế độ đều cập nhật cùng nhau khi bạn điều chỉnh khoảng cách, tiêu đề, góc tròn và hiệu ứng động.
3. "Cửa sổ bật lên và biểu tượng" có thể thay thế một PNG duy nhất và điều chỉnh nền, đường viền và các góc tròn của cửa sổ bật lên. "Xong" quay lại trình chỉnh sửa. Việc đặt lại sẽ xóa tất cả các thay thế trong bản nháp, vui lòng xuất phiên bản bạn muốn giữ lại trước.
4. Sau khi đổi tên, nhấp vào "Xuất chủ đề" và lưu dưới dạng .theme.json. Mở trong Cài đặt của QDeck → Chủ đề và Phối màu → Nhập chủ đề. Tệp có thể được nhập lại vào trình chỉnh sửa trong tương lai để tiếp tục sửa đổi. Vui lòng xuất trước khi đóng trình chỉnh sửa, bản nháp sẽ không được lưu tự động.
5. Nhấp vào nút chuyển đổi sáng sang tối ở đầu QDeck để xem hai phiên bản của cùng một tác phẩm. Chọn màu sáng, màu tối tích hợp hoặc làm theo hệ thống để thoát khỏi chủ đề. Nếu lời nhắc thay thế cùng tên hoặc độ tương phản thấp xuất hiện trong quá trình nhập, vui lòng kiểm tra bản xem trước trước.

## Ví dụ và chia sẻ

"Chủ đề của tôi" là mẫu cơ bản. "Rừng thông" sử dụng hơi thở, "Iris" sử dụng ánh sáng nổi và phần còn lại theo mặc định là tĩnh. Khi xuất bản tác phẩm của mình, bạn nên đính kèm hai ảnh chụp màn hình, phiên bản nông và tối, phiên bản áp dụng, mô tả hiệu ứng động, tác giả, nguồn tài liệu và giấy phép. Vui lòng chỉ chia sẻ các biểu tượng mà bạn có quyền sử dụng. Người dùng chỉ cần tệp JSON chủ đề.

## Làm giao diện v1

Giới hạn tệp JSON UTF-8 là 256 KiB. Các trường bắt buộc là phiên bản (số nguyên 1), tên (1 đến 24 ký tự có thể in được), sáng, tối, kiểu và biểu tượng. Các trường hoặc tập lệnh không xác định sẽ không được tải. Có thể sử dụng trực tiếp[Mẫu cơ bản](../../../../templates/我的主题.theme.json)。

Các số 0, 1, 2 của các góc, mật độ, loại, bật lên theo phong cách tương ứng với 3 bánh răng từ nhỏ đến lớn. Chuyển động sử dụng 0 để biểu thị trạng thái tĩnh, 1 để biểu thị hơi thở của biểu tượng điều hướng đã chọn và 2 để biểu thị ánh sáng nổi. Hoạt ảnh cập nhật cứ sau 50 mili giây, chu kỳ khoảng 3,2 giây. Hình ảnh động sẽ bị tạm dừng khi rút khay hoặc đóng giao diện. Chủ đề không hỗ trợ tập lệnh, video và tài liệu tham khảo tài nguyên bên ngoài.

Mỗi màu sáng và tối đều chứa các màu bên dưới ở định dạng #RRGGBB. Cửa sổ bật lên đề cập đến các cửa sổ bật lên và thanh nhắc nhở tự vẽ của QDeck. Cửa sổ hệ thống Windows được quản lý bởi hệ thống.

| trường | Mục đích |
|---|---|
| popup_bg | Nền bật lên |
| popup_line | Đường viền cửa sổ bật lên |
| bg | Trang |
| card | thẻ |
| soft | Kiểm soát |
| line | dải phân cách |
| text | văn bản |
| muted | văn bản phụ trợ |
| accent | màu nhấn |
| on_accent | văn bản nút |
| selection | Chọn nền |
| warning | cảnh báo |
| cpu | đường cong CPU |
| gpu | GPU và bộ nhớ video |
| ram | bộ nhớ vật lý |
| pagefile | bộ nhớ ảo |
| ram_track | Khe cắm dưới cùng của bộ nhớ |
| pagefile_track | máng ảo |
| gpu_track | Khe cắm dưới cùng của bộ nhớ |

## Biểu tượng nút tùy chọn

các biểu tượng có thể là một đối tượng trống. Mỗi mục sau đây có thể được thay thế độc lập. Các biểu tượng không xác định sử dụng kiểu mặc định. Bạn nên sử dụng PNG hình vuông có nền trong suốt, chiều rộng và chiều cao tối đa là 4096 pixel. Biểu tượng được chia tỷ lệ, căn giữa và xuất dưới dạng chuỗi Base64 48 × 48, từng dòng của pixel thô RGBA8888. Các biểu tượng chia sẻ sáng và tối, nên kiểm tra khả năng hiển thị trên cả hai nền.

| trường | vị trí |
|---|---|
| layout-dashboard | Tổng quan |
| fan | quạt |
| keyboard | thiết bị ngoại vi |
| chart-no-axes-combined | lịch sử |
| settings | cài đặt |
| circle-question-mark | Mô tả |
| search | Tìm kiếm |
| sun | chuyển sang màu sáng |
| moon | chuyển sang bóng tối |
| fullscreen | toàn màn hình |
| compact | cửa sổ nhỏ |
| model | Chi tiết thiết bị |
| ec | chẩn đoán EC |
| disclosure | Giải pháp quạt |
| touchpad | bàn di chuột |
| camera | máy ảnh |

## Xây dựng độc lập

Sử dụng Python 3.13, PySide6 và PyInstaller 6 trên Windows x64. Chạy lệnh sau.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Dist/QDeckThemeEditor.exe được tạo có thể chạy độc lập. Mã nguồn được cấp phép theo giấy phép MIT đi kèm. Ngoài ra, vui lòng lưu ý giấy phép cho Qt, PySide6 và các thành phần khác của bên thứ ba khi phân phối thành phẩm.
