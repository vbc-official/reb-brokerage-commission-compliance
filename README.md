# Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-brokerage-commission-compliance` | **Giấy phép:** MIT

Thiết lập quy chế hoạt động sàn giao dịch bất động sản, điều kiện hành nghề môi giới cá nhân và soạn thảo hợp đồng dịch vụ môi giới, phiếu xác nhận khách hàng, hợp đồng chia sẻ hoa hồng tuân thủ Luật KDBĐS 2023.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi thành lập hoặc tái cấu trúc sàn giao dịch bất động sản theo quy định mới của Luật KDBĐS 2023.
- Khi doanh nghiệp hoặc cá nhân môi giới ký hợp đồng phân phối F1/F2 với chủ đầu tư hoặc hợp đồng môi giới chuyển nhượng thứ cấp.
- Khi cần bảo vệ quyền hưởng hoa hồng môi giới, tránh tình trạng chủ nhà và khách mua cắt cầu hoặc chậm thanh toán phí.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-brokerage-commission-compliance` để thực hiện: Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy chế sàn giao dịch, môi giới BĐS và hợp đồng hoa hồng hợp lệ."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Kinh doanh bất động sản số 29/2023/QH15 (Chương VII về sàn giao dịch BĐS và môi giới BĐS).
- Nghị định 96/2024/NĐ-CP quy định chi tiết một số điều của Luật Kinh doanh bất động sản.
- Luật Thuế TNCN và Luật Thuế GTGT về khấu trừ thuế 10% đối với hoa hồng môi giới cá nhân và xuất hóa đơn GTGT.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô hình kinh doanh** | Sàn giao dịch BĐS phân phối dự án (F1/F2) hay đơn vị môi giới chuyển nhượng, cho thuê thứ cấp. |
| **Chứng chỉ hành nghề môi giới** | Số lượng nhân sự có chứng chỉ hành nghề môi giới BĐS còn hiệu lực, thông tin người quản lý điều hành sàn. |
| **Cấu trúc phí và điều kiện chi trả** | Tỷ lệ hoa hồng (%), mức thưởng nóng (bonus), mốc kích hoạt thanh toán (ký cọc, ký HĐMB hay giải ngân 30%). |
| **Quy trình xác nhận khách hàng** | Phiếu xác nhận dẫn khách (Viewing Form), cơ chế bảo vệ khách hàng (Protection Period) trong 3-6 tháng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mô hình kinh doanh": "<Sàn giao dịch BĐS phân phối dự án (F1/F2) hay đơ>",
  "Chứng chỉ hành nghề môi giới": "<Số lượng nhân sự có chứng chỉ hành nghề môi giới>",
  "Cấu trúc phí và điều kiện chi trả": "<Tỷ lệ hoa hồng (%), mức thưởng nóng (bonus), mốc>",
  "Quy trình xác nhận khách hàng": "<Phiếu xác nhận dẫn khách (Viewing Form), cơ chế >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện pháp lý của Sàn giao dịch và Cá nhân môi giới
  - Đảm bảo cá nhân môi giới phải có chứng chỉ hành nghề và phải hành nghề trong một doanh nghiệp kinh doanh dịch vụ sàn giao dịch BĐS hoặc doanh nghiệp kinh doanh dịch vụ môi giới BĐS (không được hành nghề tự do độc lập như trước).
  - Kiểm tra điều kiện thành lập sàn: có quy chế hoạt động, tên, địa chỉ ổn định, người quản lý điều hành có chứng chỉ và đăng ký hoạt động với cơ quan quản lý nhà nước.

### Bước 2: Soạn thảo Quy chế hoạt động sàn và quy trình phòng chống rửa tiền
  - Ban hành Quy chế hoạt động của sàn bao gồm quy trình tiếp nhận sản phẩm, kiểm tra pháp lý BĐS trước khi đưa lên sàn, công khai thông tin và lưu trữ hồ sơ giao dịch.
  - Thiết lập quy trình nhận biết khách hàng (KYC) và báo cáo giao dịch đáng ngờ theo Luật Phòng, chống rửa tiền.

### Bước 3: Soạn Hợp đồng dịch vụ môi giới và Phiếu xác nhận dẫn khách
  - Quy định rõ phạm vi công việc môi giới, thời hạn độc quyền (nếu có), tỷ lệ hoa hồng, thời hạn thanh toán và điều kiện cắt cầu.
  - Thiết kế Phiếu xác nhận dẫn khách có chữ ký bên mua/thuê và bên bán/cho thuê (hoặc xác nhận qua tin nhắn/email định danh) kèm thời hạn bảo lưu khách hàng.

### Bước 4: Thiết lập cơ chế chi trả hoa hồng và tuân thủ thuế
  - Quy định thanh toán thù lao, hoa hồng môi giới BĐS phải thực hiện bằng chuyển khoản qua ngân hàng theo quy định Luật KDBĐS 2023.
  - Thực hiện xuất hóa đơn GTGT (10%) giữa các doanh nghiệp/sàn; hoặc khấu trừ thuế TNCN 10% tại nguồn trước khi chi trả hoa hồng cho cộng tác viên/nhân viên môi giới cá nhân.

### Bước 5: Lưu trữ hồ sơ giao dịch và giải quyết tranh chấp hoa hồng
  - Lưu giữ hợp đồng môi giới, phiếu dẫn khách, biên bản đối chiếu công nợ và chứng từ chuyển khoản tối thiểu 5 năm.
  - Thiết lập quy trình đối chiếu chốt giao dịch (Deal Closing Checklist) trước khi giải ngân thưởng nóng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Từ 01/08/2024 (Luật KDBĐS 2023): Cá nhân hành nghề môi giới BĐS không được hành nghề tự do mà bắt buộc phải thuộc một doanh nghiệp dịch vụ môi giới hoặc sàn giao dịch BĐS.
- Doanh nghiệp kinh doanh dịch vụ môi giới BĐS phải có tối thiểu 01 cá nhân có chứng chỉ hành nghề môi giới BĐS.
- Thanh toán thù lao, hoa hồng môi giới BĐS từ chủ đầu tư hoặc khách hàng cho doanh nghiệp môi giới bắt buộc thực hiện qua chuyển khoản ngân hàng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ký hợp đồng môi giới với cá nhân không có chứng chỉ hành nghề hoặc không thông qua pháp nhân sàn/công ty môi giới, dẫn đến hợp đồng có nguy cơ vô hiệu và chi phí bị loại khi quyết toán thuế.
- [!] Không có Phiếu xác nhận dẫn khách hoặc điều khoản bảo vệ khách hàng sau khi hết hạn hợp đồng môi giới, khiến khách và chủ nhà tự giao dịch để trốn phí.
- [!] Chi trả hoa hồng bằng tiền mặt hoặc không khấu trừ 10% thuế TNCN đối với cộng tác viên bán hàng vãng lai.

### Checklist đầu ra bắt buộc
- [ ] Quy chế hoạt động Sàn giao dịch BĐS chuẩn Luật KDBĐS 2023.
- [ ] Mẫu Hợp đồng dịch vụ môi giới (độc quyền và không độc quyền) và Hợp đồng liên kết phân phối F1-F2.
- [ ] Mẫu Phiếu xác nhận dẫn khách (Viewing Confirmation) và Biên bản đối chiếu hoa hồng.
- [ ] Checklist tuân thủ thuế GTGT/TNCN và thanh toán qua ngân hàng cho bộ phận kế toán.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-brokerage-commission-compliance.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-brokerage-commission-compliance` (Windows) hoặc `~/.gemini/config/plugins/reb-brokerage-commission-compliance` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-brokerage-commission-compliance/` vào `.agents/skills/reb-brokerage-commission-compliance` hoặc `.claude/skills/reb-brokerage-commission-compliance`.

### Cấu trúc tệp trong Repository
```text
reb-brokerage-commission-compliance/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-brokerage-commission-compliance/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
