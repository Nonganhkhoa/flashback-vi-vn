# Flashback — Bản Việt hoá

Bản dịch tiếng Việt cho giao diện mod **Flashback** — công cụ ghi lại, phát lại và quay những thước phim điện ảnh trong Minecraft Java.

> 🔗 **Trang gốc của mod:** [modrinth.com/mod/flashback](https://modrinth.com/mod/flashback)  
> 💻 **Mã nguồn gốc:** [github.com/Moulberry/Flashback](https://github.com/Moulberry/Flashback)

| Thành phần | Phiên bản |
| --- | --- |
| Flashback (mod gốc) | 0.39.10 |
| Minecraft | 1.21.1 (Fabric) |
| Ngôn ngữ | Tiếng Việt (`vi_vn`) |
| Định dạng gói tài nguyên | 34 |

## Giới thiệu

- Dịch **438/438 chuỗi** giao diện của Flashback: menu, tuỳ chọn, tooltip, thông báo, mẹo, keyframe, xuất video...
- Giữ nguyên khoá, placeholder (`%s`, `%d`, `%1$s`, `%.1f`, `%%`...) và định dạng xuống dòng của bản gốc.
- Phát hành dưới dạng **gói tài nguyên (resource pack)**, chỉ chứa tệp ngôn ngữ — không chứa mã nguồn hay jar của mod.
- Bạn vẫn cần cài **Flashback gốc** và **Fabric API** như bình thường.

## Cài đặt

### Cách 1 — Gói tài nguyên (khuyến nghị)

1. Tải tệp `Flashback-Vi-VN-1.0.0.zip` tại [Releases](https://github.com/Nonganhkhoa/flashback-vi-vn/releases/latest).
2. Chép tệp vào thư mục `resourcepacks`:

   | Nền tảng | Đường dẫn |
   | --- | --- |
   | Modrinth App | `%APPDATA%\ModrinthApp\profiles\Fabric 1.21.1\resourcepacks` |
   | Vanilla / launcher khác | `.minecraft/resourcepacks` |

3. Trong game mở **Tuỳ chọn... → Gói tài nguyên...**, tìm **Flashback — Bản Việt hoá** và bật lên.
4. Đặt ngôn ngữ game là **Tiếng Việt**: **Tuỳ chọn... → Ngôn ngữ...**. (Game của bạn đã ở `vi_vn` thì bỏ qua bước này.)
5. Game tự tải lại tài nguyên; nếu giao diện Flashback chưa đổi, hãy mở lại bản ghi/thế giới hoặc khởi động lại game.

> Không cần bật gói tài nguyên này cho các mod khác. Bạn có thể tắt nó bất cứ lúc nào.

### Cách 2 — Chèn trực tiếp vào jar mod (không bắt buộc)

Dùng cách này nếu bạn không muốn dùng gói tài nguyên:

1. Tải tệp [assets/flashback/lang/vi_vn.json](assets/flashback/lang/vi_vn.json) (hoặc nhấn **Raw**).
2. Mở `Flashback-0.39.10-for-MC1.21.1.jar` bằng 7-Zip / WinRAR.
3. Thêm tệp vào đúng đường dẫn `assets/flashback/lang/vi_vn.json` trong jar.
4. Lưu lại và khởi động lại game.

> ⚠️ Cập nhật Flashback sẽ ghi đè file jar và làm mất bản dịch chèn trực tiếp. Khi đó hãy chèn lại hoặc chuyển sang dùng gói tài nguyên.

### Cách 3 — Dùng repo làm gói tài nguyên

Nhấn **Code → Download ZIP** trên GitHub rồi chép tệp ZIP vào `resourcepacks` cũng được, vì `pack.mcmeta` nằm ở thư mục gốc của repo. Cách 1 vẫn gọn hơn.

## Cấu trúc

```text
pack.mcmeta                    # Khai báo gói tài nguyên (pack format 34 — MC 1.21/1.21.1)
pack.png                       # Biểu tượng gói
assets/flashback/lang/vi_vn.json   # Bản dịch tiếng Việt
reference/en_us.json           # Bản tiếng Anh gốc của Flashback 0.39.10 (để đối chiếu)
LICENSE                        # Văn bản giấy phép CC BY 4.0
ATTRIBUTION.md                 # Ghi công tác giả và nguồn gốc
scripts/validate.py            # Kiểm tra khoá, placeholder, định dạng
scripts/build_release.py       # Đóng gói file ZIP phát hành
```

## Kiểm tra

Yêu cầu Python 3:

```bash
python scripts/validate.py
python scripts/build_release.py
```

Script kiểm tra sẽ so sánh `vi_vn.json` với `reference/en_us.json` về số lượng khoá, placeholder và số dòng xuống dòng. File ZIP được tạo trong thư mục `dist/`.

## Góp ý / cập nhật

- Nếu còn chuỗi tiếng Anh chưa dịch hoặc dịch chưa hay, hãy mở **Issue** kèm ảnh chụp hoặc tên khoá.
- Pull request luôn được hoan nghênh. Vui lòng chạy `python scripts/validate.py` trước khi gửi PR.
- Khi Flashback ra phiên bản mới, chuỗi mới có thể chưa có trong bản dịch này.

## Ghi công và giấy phép

- **Bản dịch tiếng Việt:** Nonganhkhoa (Khoa236VN) — [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Tệp `en_us.json` gốc:** © 2024 Moulberry — CC BY 4.0, theo [LICENSE.md của Flashback](https://github.com/Moulberry/Flashback/blob/master/LICENSE.md). Các tệp ngôn ngữ của Flashback được dự án gốc cấp phép CC BY 4.0; mã nguồn mod giữ toàn bộ quyền và **không** được phân phối lại trong repository này.
- Flashback là dự án của Moulberry. Repository này là bản dịch cộng đồng, **không liên kết chính thức** với tác giả mod.

Xem [LICENSE](LICENSE) (CC BY 4.0) và [ATTRIBUTION.md](ATTRIBUTION.md) để biết chi tiết ghi công.

## English

Vietnamese localization for **Flashback 0.39.10** (Minecraft 1.21.1, Fabric). All 438 UI strings are translated. This repository only distributes the language files, which are licensed CC BY 4.0 by the original project; no mod code or jar is included. Install it as a resource pack, enable it in-game, and select Vietnamese as the game language.

Original mod: [modrinth.com/mod/flashback](https://modrinth.com/mod/flashback) · Source: [github.com/Moulberry/Flashback](https://github.com/Moulberry/Flashback)
