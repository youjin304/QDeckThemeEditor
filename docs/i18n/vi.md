# Trình chỉnh sửa chủ đề QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Polski](pl.md)

> Bản dịch máy. Xem bản gốc tiếng Trung.


Chọn ngôn ngữ giao diện ở góc trên bên phải. Vui lòng sử dụng QDeck 5.37 trở lên để bố trí, điều khiển và biểu tượng trạng thái.

Phiên bản mã nguồn hiện tại là **Trình chỉnh sửa chủ đề 1.1.0**。[Kiểu chữ, biểu tượng và biểu tượng cảm xúc trạng thái v3](vi/docs/Theme-v3.md) · [Hướng dẫn tạo và tương thích chủ đề lớp](vi/docs/Theme-v2.md) · Phiên bản trên trang tải xuống phải tuân theo Dấu phát hành.

cho [QDeck](https://github.com/youjin304/QDeck) Tạo chủ đề cho phiên bản 5.36.9 trở lên. Trình chỉnh sửa chạy độc lập và hỗ trợ Windows x64. Hình ảnh chỉ được tô màu cục bộ.

[Tải xuống trình chỉnh sửa](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Tải xuống sáu bộ mẫu](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Tạo hướng dẫn và danh sách biểu tượng](vi/docs/README.md) · [Phiên bản và tổng kiểm tra](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Bản xem trước nhẹ nhàng của chủ đề Rừng thông](../preview.png)

## [Giáng sinh của Aiyin · Mẫu thuyết trình v3](vi/templates/anon-christmas/README.md)

Tải xuống phiên bản tiêu chuẩn, phiên bản thở hoặc phiên bản biểu tượng thuần túy, sau đó nhập nó để trải nghiệm bố cục thẻ, thay thế biểu tượng nhân vật, biểu thức trạng thái và điểm kiểm soát bông tuyết. Cần có trình soạn thảo và chương trình chính hỗ trợ v3. Các ví dụ là tác phẩm không chính thức của người hâm mộ và hình ảnh nhân vật không áp dụng cho giấy phép mã nguồn MIT của kho lưu trữ.

## Tạo chủ đề đầu tiên của bạn

1. Mở QDeckThemeEditor.exe, nhấp vào "Chọn màu từ hình ảnh" hoặc chọn cài đặt trước.
2. Chuyển đổi chế độ xem trước sáng và tối. Bạn có thể sửa đổi 19 màu của từng chế độ, thay thế các biểu tượng PNG ở 16 vị trí và đặt cửa sổ bật lên, góc tròn, khoảng cách, tiêu đề và hình động điều hướng.
3. Điền tên chủ đề, nhấp vào "Xuất chủ đề" và lưu dưới dạng .theme.json. Sau khi đóng trình chỉnh sửa, tệp đã xuất có thể được mở lại để sửa đổi.
4. Chọn tệp trong "Cài đặt → Chủ đề và Màu sắc → Nhập Chủ đề" trong QDeck. Khi chia sẻ chỉ cần gửi file này.

## Chọn một mẫu

| [mẫu](../../templates) | Hiệu ứng điều hướng |
|---|---|
| chủ đề của tôi | Màu mặc định và biểu tượng tĩnh |
| rừng thông | thở |
| mống mắt | trôi nhẹ |
| Sakura buổi tối, vịnh, caramel | tĩnh |

Các định dạng chủ đề từ v1 đến v3 chỉ chứa dữ liệu. Hiệu ứng động được QDeck phát và chủ đề không thể tải tập lệnh hoặc truy cập phần cứng. Tắt hoạt ảnh giao diện QDeck để tạm dừng.

## Chạy từ nguồn

Sử dụng Windows x64 và Python 3.13, chạy lệnh sau ở thư mục gốc của kho lưu trữ.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Tệp thực thi được tạo trong `dist/QDeckThemeEditor.exe`. Chào mừng bạn đến chia sẻ mẫu thông qua Yêu cầu kéo. Vui lòng đính kèm bản xem trước nông và tối, phiên bản hiện hành và hướng dẫn cấp phép tài liệu.

## giấy phép

Mã nguồn dự án được thông qua [MIT](../../LICENSE). biểu tượng kiểm tra theo dõi [Giấy phép Lucid](../../data/icons/lucide/LICENSE.txt)。[Mô tả thành phần của bên thứ ba](vi/THIRD_PARTY.md)。
