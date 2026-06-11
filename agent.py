from anthropic import Anthropic
from dotenv import load_dotenv

from datetime import datetime

load_dotenv()
client = Anthropic()

FAKE_EMAILS = [
    {
        "from": "sep@cty.com",
        "subject": "Họp dự án thứ 5",
        "body": "Chào team, mình chốt lịch họp dự án vào 9h sáng thứ 5 tuần này tại phòng họp tầng 3. Mọi người chuẩn bị báo cáo tiến độ phần mình phụ trách và gửi slide cho mình trước 5h chiều thứ 4 nhé. Cảm ơn cả nhà."
    },
    {
        "from": "spam@x.com",
        "subject": "Trúng thưởng",
        "body": "CHÚC MỪNG! Bạn là khách hàng may mắn trúng thưởng 500.000.000 VNĐ và 1 iPhone 16 Pro Max. Vui lòng truy cập link bên dưới và cung cấp thông tin tài khoản ngân hàng để nhận thưởng ngay hôm nay!!! Click: http://bit.ly/trung-thuong-ngay"
    },
    {
        "from": "hr@cty.com",
        "subject": "Thông báo lịch nghỉ lễ 30/4 - 1/5",
        "body": "Kính gửi toàn thể nhân viên, công ty thông báo lịch nghỉ lễ từ ngày 30/4 đến hết 1/5. Nhân viên đi làm lại từ ngày 2/5. Phòng ban nào có lịch trực vui lòng đăng ký với HR trước thứ 6."
    },
    {
        "from": "noreply@shopee.vn",
        "subject": "Đơn hàng của bạn đã được giao",
        "body": "Đơn hàng #240518XYZ của bạn đã giao thành công lúc 14:30 ngày 18/05. Cảm ơn bạn đã mua sắm tại Shopee. Đánh giá sản phẩm để nhận 200 xu nhé!"
    },
    {
        "from": "ketoan@doitac.com",
        "subject": "Đề nghị thanh toán công nợ tháng 4",
        "body": "Kính gửi anh/chị, công ty chúng tôi xin gửi bảng đối chiếu công nợ tháng 4 với số tiền 45.320.000 VNĐ. Đề nghị quý công ty thanh toán trước ngày 25/05. Chi tiết hóa đơn đính kèm. Trân trọng."
    },
]

tools = [
    {
    "name" : "get_current_time",
    "description" : "lấy giờ hiện tại",
    "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
    "name" : "search_emails",
    "description" : "tìm email theo từ khóa",
    "input_schema" :
        {"type":"object", "properties":{
            "keyword": {"type": "string", "description": "từ khóa cần tìm"}
        },
        "required":["keyword"]}
    },
    {
    "name" : "list_emails",
    "description" : "Đọc toàn bộ email trong hộp thư",
    "input_schema":{"type": "object", "properties": {}, "required": []}
    },
    {
    "name" : "draft_reply",
    "description" : "Soạn email trả lời nháp",
    "input_schema":{"type": "object",
                    "properties": {
                        "to": {"type":"string", "description":"xin địa chỉ người nhậ"},
                        "content": {"type":"string", "description":"nội dung email trả lời"}
                        },
                    "required": ["to","content"]}
    },
]


def get_current_time(): return datetime.now().strftime("%H:%M %d/%m/%Y")

def search_emails(keyword) :
    ket_qua = []
    for email in FAKE_EMAILS:
        if keyword.lower() in email["subject"].lower() or keyword.lower() in email["body"].lower() :
            ket_qua.append(f"Từ {email['from']} - {email['subject']}: {email['body']}")
    if not ket_qua :
        return "không tìm thấy email nào."
    else :
        return "\n".join(ket_qua)

def list_emails():
    danh_sach = []
    for email in FAKE_EMAILS:
            danh_sach.append(f"Từ {email['from']} - {email['subject']}: {email['body']}")
    if not danh_sach :
        return "không tìm thấy email nào."
    else:
        return "\n".join(danh_sach)
    
def draft_reply(to, content) :
    return f"Đã tạp nháp gửi {to}:\n\n{content}"


def run_agent(question):
    messages = [{"role": "user", "content": question}]
    while True:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1000,
            system=(
                "Bạn là trợ lý email. Phân loại email thành 4 nhãn: "
                "🔴 urgent / 🟡 can wait / ⚫ spam / 📅 meeting. "
                "Khi user yêu cầu trả lời hoặc xử lý MỘT email cụ thể, hãy TỰ dùng tool "
                "(search_emails hoặc list_emails) để tìm email đó và lấy địa chỉ người gửi, "
                "rồi tự soạn nội dung và gọi draft_reply. "
                "KHÔNG hỏi lại user những thông tin bạn có thể tự tìm bằng tool."
            ),

            tools=tools,
            messages=messages
        )
        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    if block.name == "get_current_time":
                        ket_qua = get_current_time()
                    elif block.name == "search_emails":
                        ket_qua = search_emails(block.input["keyword"])
                    elif block.name == "list_emails":
                        ket_qua = list_emails()
                    elif block.name == "draft_reply":
                        ket_qua = draft_reply(block.input["to"], block.input["content"])
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": ket_qua
                    })
            messages.append({"role": "user", "content": tool_results})
        else:
            return response.content[0].text       # return thay vì print + break


if __name__ == "__main__":
    print(run_agent("Đọc inbox và phân loại giúp tôi"))
    print(run_agent("Soạn email trả lời cho email họp"))
