# AI Email Assistant Agent

Trợ lý email AI tự chủ — **đọc inbox, phân loại email, tìm kiếm và tự soạn email trả lời** bằng cơ chế **tool use / function calling** của Claude. Người dùng chỉ cần nói bằng ngôn ngữ tự nhiên, agent tự quyết định gọi công cụ nào để hoàn thành yêu cầu.

> Demo dùng **inbox mẫu** (dữ liệu giả trong code). Kiến trúc có thể mở rộng để nối Gmail API thật.

## Tính năng

- 📥 **Đọc & phân loại** email vào 4 nhãn: 🔴 urgent / 🟡 can wait / ⚫ spam / 📅 meeting
- 🔎 **Tìm kiếm** email theo từ khóa
- ✍️ **Tự soạn email trả lời** — agent tự tìm email liên quan rồi viết nội dung, không cần người dùng nhập thủ công
- 🕒 Xem giờ hiện tại
- 💬 Giao diện chat (Streamlit)

## Cách hoạt động (Agent loop)

```
Người dùng hỏi → Claude quyết định gọi tool → code chạy tool → trả kết quả về Claude
→ Claude dùng kết quả để trả lời hoặc gọi tiếp tool → lặp đến khi hoàn thành
```

Claude là "bộ não quyết định", code Python là "tay chân thực thi". Các tool: `list_emails`, `search_emails`, `draft_reply`, `get_current_time`.

## Tech stack

Python · Anthropic API (Claude Haiku) · Tool use / Function calling · Streamlit

## Cách chạy

1. Tạo và kích hoạt virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1     # Windows PowerShell
   ```
2. Cài thư viện:
   ```bash
   pip install -r requirements.txt
   ```
3. Tạo file `.env` và điền API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```
4. Chạy app:
   ```bash
   streamlit run app.py
   ```

## Cấu trúc

- `agent.py` — định nghĩa tools + vòng lặp agent (`run_agent`)
- `app.py` — giao diện chat Streamlit
- `requirements.txt` — thư viện cần cài

## Giới hạn

- Dùng inbox mẫu (chưa nối email thật).
- Mỗi câu hỏi xử lý độc lập (chưa có bộ nhớ hội thoại đa lượt) — nên hỏi câu trọn vẹn trong một lượt.
