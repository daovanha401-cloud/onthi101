# -*- coding: utf-8 -*-
"""
==============================================================
  WEB ÔN THI TUYỂN SINH VÀO LỚP 10 — TOÁN · NGỮ VĂN · TIẾNG ANH
  - Lý thuyết trọng tâm 3 môn
  - Luyện đề trắc nghiệm có bấm giờ, chấm điểm, lời giải
  - Tiếng Anh: LUYỆN NGHE (máy đọc) + LUYỆN NÓI (nhận diện giọng nói)
--------------------------------------------------------------
  Chỉ dùng thư viện có sẵn của Python, KHÔNG cần cài thêm gì.
  Chạy:  python thi_vao_10.py   -> mở http://localhost:8000
  Lưu ý: Luyện nói nên dùng Google Chrome hoặc Microsoft Edge,
         cho phép dùng micro và cần có kết nối Internet.
  TRỢ LÝ AI (tùy chọn): cài thư viện  ->  pip install anthropic
         rồi dán khóa API vào biến API_KEY bên dưới (hoặc đặt biến
         môi trường ANTHROPIC_API_KEY). Không có khóa thì trợ lý
         vẫn chạy ở chế độ offline (tra cứu lý thuyết có sẵn).
==============================================================
"""
import html
import json
import os
import random
import re
import threading
import webbrowser
from urllib.parse import urlparse, parse_qs
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

PORT = 8000
NGAY_THI = "2027-06-01"   # Ngày thi dự kiến (sửa theo tỉnh/thành của bạn)
# cloudflared tunnel --url http://localhost:8000
# ---- Cấu hình TRỢ LÝ AI ----
API_KEY = ""                 # Dán khóa API Anthropic vào giữa hai dấu ngoặc kép (KHÔNG chia sẻ file khi đã dán khóa)
MODEL_AI = "claude-opus-5-5" # Mô hình AI sử dụng

# ==============================================================
# 1. LÝ THUYẾT
# ==============================================================
LY_THUYET = {
    "toan": [
        # --- HỌC KÌ I (SGK KẾT NỐI TRI THỨC - TẬP 1) ---
        {"ten": "[HK1 - Ch.I] Phương trình & Hệ hai phương trình bậc nhất hai ẩn", "noi_dung": """
<ul>
<li>Phương trình bậc nhất hai ẩn có dạng <span class="ct">ax + by = c</span> (a, b không đồng thời bằng 0).</li>
<li>Hệ hai phương trình bậc nhất hai ẩn gồm hai phương trình bậc nhất hai ẩn cùng có nghiệm chung.</li>
<li><b>Phương pháp thế:</b> biểu diễn một ẩn theo ẩn kia từ một phương trình rồi thế vào phương trình còn lại.</li>
<li><b>Phương pháp cộng đại số:</b> biến đổi hệ số của một ẩn bằng nhau hoặc đối nhau rồi cộng/trừ từng vế.</li>
<li><b>Giải bài toán bằng cách lập hệ phương trình:</b> chọn ẩn (kèm đơn vị, điều kiện) → lập hệ → giải hệ → đối chiếu điều kiện và kết luận.</li>
</ul>"""},
        {"ten": "[HK1 - Ch.II] Phương trình quy về bậc nhất 1 ẩn, Bất đẳng thức & Bất phương trình", "noi_dung": """
<ul>
<li>Phương trình tích <span class="ct">(ax + b)(cx + d) = 0</span> ⇔ ax + b = 0 hoặc cx + d = 0.</li>
<li>Phương trình chứa ẩn ở mẫu: đặt điều kiện xác định (mẫu thức ≠ 0) → quy đồng, khử mẫu → giải → loại nghiệm không thỏa mãn ĐKXĐ.</li>
<li><b>Bất đẳng thức:</b> liên hệ giữa thứ tự và phép cộng, phép nhân (nhân với số dương giữ nguyên chiều; nhân với số âm đổi chiều bất đẳng thức).</li>
<li><b>Bất phương trình bậc nhất một ẩn:</b> dạng <span class="ct">ax + b &gt; 0</span> (hoặc &lt;, ≥, ≤ với a ≠ 0).</li>
</ul>"""},
        {"ten": "[HK1 - Ch.III] Căn bậc hai, Căn bậc ba & Rút gọn biểu thức chứa căn", "noi_dung": """
<ul>
<li>Căn bậc hai của số không âm a là x sao cho <span class="ct">x² = a</span>; căn bậc hai số học là số x ≥ 0.</li>
<li>√A xác định ⇔ <b>A ≥ 0</b>; hằng đẳng thức <span class="ct">√(A²) = |A|</span>.</li>
<li>Khai phương tích và thương: <span class="ct">√(A·B) = √A · √B</span> (A, B ≥ 0); <span class="ct">√(A/B) = √A / √B</span> (A ≥ 0, B &gt; 0).</li>
<li>Đưa thừa số ra ngoài/vào trong dấu căn, trục căn thức ở mẫu, rút gọn biểu thức chứa căn.</li>
<li><b>Căn bậc ba:</b> căn bậc ba của số a là x sao cho <span class="ct">x³ = a</span> (mọi số thực a đều có đúng một căn bậc ba, kí hiệu ³√a).</li>
</ul>
<div class="vd"><b>Ví dụ:</b> √(3 − √10)² = |3 − √10| = √10 − 3 (vì 3 &lt; √10).</div>"""},
        {"ten": "[HK1 - Ch.IV] Hệ thức lượng trong tam giác vuông", "noi_dung": """
<p>Cho ΔABC vuông tại A, đường cao AH, BC = a, AC = b, AB = c, CH = b', BH = c', AH = h:</p>
<ul>
<li>Định lí Pi-ta-go: <span class="ct">a² = b² + c²</span>.</li>
<li>Hệ thức cạnh góc vuông và hình chiếu: <span class="ct">b² = a·b'</span> ; <span class="ct">c² = a·c'</span>.</li>
<li>Hệ thức đường cao: <span class="ct">h² = b'·c'</span> ; <span class="ct">a·h = b·c</span> ; <span class="ct">1/h² = 1/b² + 1/c²</span>.</li>
<li><b>Tỉ số lượng giác của góc nhọn α:</b> <span class="ct">sin α = đối/huyền</span> ; <span class="ct">cos α = kề/huyền</span> ; <span class="ct">tan α = đối/kề</span> ; <span class="ct">cot α = kề/đối</span>.</li>
<li>Góc phụ nhau (α + β = 90°): <span class="ct">sin α = cos β</span> ; <span class="ct">tan α = cot β</span>.</li>
</ul>"""},
        {"ten": "[HK1 - Ch.V] Đường tròn, Vị trí tương đối & Tiếp tuyến", "noi_dung": """
<ul>
<li>Tính đối xứng của đường tròn: tâm đối xứng là tâm đường tròn; mọi đường thẳng đi qua tâm là trục đối xứng.</li>
<li>Quan hệ vuông góc giữa đường kính và dây; liên hệ giữa độ dài dây và khoảng cách từ tâm đến dây.</li>
<li>Vị trí tương đối của đường thẳng và đường tròn (khoảng cách d, bán kính R): cắt nhau (d &lt; R), tiếp xúc (d = R), không giao nhau (d &gt; R).</li>
<li><b>Tiếp tuyến của đường tròn:</b> vuông góc với bán kính tại tiếp điểm. Hai tiếp tuyến cắt nhau tại một điểm cách đều hai tiếp điểm, tia nối điểm đó với tâm là tia phân giác của góc tạo bởi hai tiếp tuyến và hai bán kính đi qua tiếp điểm.</li>
<li>Vị trí tương đối của hai đường tròn (O; R) và (O'; r) với OO' = d.</li>
</ul>"""},
        # --- HỌC KÌ II (SGK KẾT NỐI TRI THỨC - TẬP 2) ---
        {"ten": "[HK2 - Ch.VI] Hàm số y = ax² (a ≠ 0) & Phương trình bậc hai một ẩn", "noi_dung": """
<ul>
<li>Đồ thị hàm số <span class="ct">y = ax² (a ≠ 0)</span> là parabol đi qua O(0; 0), nhận Oy làm trục đối xứng.</li>
<li>a &gt; 0: parabol quay bề lõm lên (GTNN y = 0 tại x = 0); a &lt; 0: parabol quay bề lõm xuống (GTLN y = 0 tại x = 0).</li>
<li>Phương trình bậc hai một ẩn <span class="ct">ax² + bx + c = 0 (a ≠ 0)</span>, biệt thức <span class="ct">Δ = b² − 4ac</span>:
  <ul><li>Δ &gt; 0: 2 nghiệm phân biệt <span class="ct">x₁,₂ = (−b ± √Δ) / 2a</span></li>
  <li>Δ = 0: nghiệm kép <span class="ct">x₁ = x₂ = −b / 2a</span> · Δ &lt; 0: vô nghiệm</li></ul></li>
<li><b>Định lí Vi-ét:</b> <span class="ct">x₁ + x₂ = −b/a</span> ; <span class="ct">x₁·x₂ = c/a</span>.</li>
<li>Tìm hai số biết tổng S và tích P: là nghiệm của <span class="ct">X² − SX + P = 0</span> (khi S² − 4P ≥ 0).</li>
</ul>"""},
        {"ten": "[HK2 - Ch.VII & VIII] Một số yếu tố Thống kê & Xác suất", "noi_dung": """
<ul>
<li><b>Thống kê:</b> bảng tần số, biểu đồ tần số (dạng cột, đoạn thẳng), bảng tần số tương đối và biểu đồ tần số tương đối.</li>
<li>Tần số tương đối: <span class="ct">f_i = (m_i / N) · 100%</span> (m_i là tần số của giá trị, N là cỡ mẫu).</li>
<li><b>Xác suất của biến cố:</b> không gian mẫu, biến cố ngẫu nhiên, xác suất của biến cố trong một số mô hình đơn giản.</li>
</ul>"""},
        {"ten": "[HK2 - Ch.IX & X] Đường tròn ngoại tiếp/nội tiếp, Tứ giác nội tiếp & Hình khối", "noi_dung": """
<ul>
<li>Đường tròn ngoại tiếp tam giác, đường tròn nội tiếp tam giác; đa giác đều và phép quay.</li>
<li><b>Góc ở tâm & góc nội tiếp:</b> góc nội tiếp bằng ½ số đo cung bị chắn; góc nội tiếp chắn nửa đường tròn bằng <b>90°</b>.</li>
<li><b>Tứ giác nội tiếp:</b> tứ giác có 4 đỉnh nằm trên một đường tròn (tổng hai góc đối bằng 180°).</li>
</ul>
<table class="bang"><tr><th>Hình khối</th><th>Diện tích xung quanh</th><th>Thể tích</th></tr>
<tr><td>Hình trụ</td><td><span class="ct">S_xq = 2πrh</span></td><td><span class="ct">V = πr²h</span></td></tr>
<tr><td>Hình nón</td><td><span class="ct">S_xq = πrl</span></td><td><span class="ct">V = ⅓πr²h</span></td></tr>
<tr><td>Hình cầu</td><td><span class="ct">S = 4πR²</span> (mặt cầu)</td><td><span class="ct">V = ⁴⁄₃πR³</span></td></tr></table>"""},
    ],
    "van": [
        # --- HỌC KÌ I (SGK KẾT NỐI TRI THỨC - TẬP 1) ---
        {"ten": "[HK1 - Bài 1] Thế giới kì ảo (Truyện truyền kì)", "noi_dung": """
<ul>
<li>Đặc trưng truyện truyền kì: yếu tố kì ảo, hoang đường đan xen yếu tố thực, gửi gắm quan niệm nhân sinh và đạo đức (gắn với các văn bản như <i>Chuyện người con gái Nam Xương</i>, <i>Dế chọi</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> nghĩa của một số yếu tố Hán Việt thông dụng; điển tích, điển cố.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (con người trong mối quan hệ với tự nhiên).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 2] Những cung bậc tâm trạng (Thơ & Thơ song thất lục bát)", "noi_dung": """
<ul>
<li>Đọc hiểu thơ trữ tình và thơ song thất lục bát: mạch cảm xúc, hình ảnh giàu sức gợi, nhịp điệu, biện pháp tu từ (gắn với <i>Nỗi niềm chinh phụ</i>, <i>Tiếng đàn mưa</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> sự biến đổi nghĩa và mở rộng nghĩa của từ; một số biện pháp tu từ.</li>
<li><b>Viết:</b> viết bài văn nghị luận phân tích một tác phẩm văn học (thơ song thất lục bát).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 3] Hồn nước nằm trong tiếng mẹ cha (Truyện thơ Nôm & Thơ)", "noi_dung": """
<ul>
<li>Đặc điểm truyện thơ Nôm: cốt truyện, nhân vật, lời thoại, bút pháp miêu tả nhân vật và cảnh ngụ tình (gắn với trích đoạn <i>Truyện Kiều</i>, <i>Lục Vân Tiên</i>, <i>Tự tình</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> lời dẫn trực tiếp và lời dẫn gián tiếp; cách dẫn lời nhân vật/tác giả.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (trong đời sống của học sinh hiện nay).</li>
</ul>"""},
        {"ten": "[HK1 - Bài 4 & 5] Khám phá vẻ đẹp văn chương & Đối diện với nỗi đau", "noi_dung": """
<ul>
<li>Đọc hiểu văn bản nghị luận văn học và kịch: xác định luận đề, luận điểm, lí lẽ, bằng chứng; xung đột kịch, lời thoại, hành động kịch (gắn với <i>Rô-mê-ô và Giu-li-ét</i>, <i>Bí ẩn của làn nước</i>…).</li>
<li><b>Thực hành tiếng Việt:</b> một số phép tu từ tu từ học (chơi chữ, điệp thanh, điệp vần…); kiến thức về kịch và văn nghị luận.</li>
<li><b>Viết:</b> viết bài văn nghị luận phân tích một tác phẩm văn học (truyện / kịch).</li>
</ul>"""},
        # --- HỌC KÌ II (SGK KẾT NỐI TRI THỨC - TẬP 2) ---
        {"ten": "[HK2 - Bài 6 & 7] Nghệ thuật chuyển thể & Hành trình khám phá sự thật", "noi_dung": """
<ul>
<li><b>Nghệ thuật chuyển thể:</b> so sánh tác phẩm văn học và bản chuyển thể (kịch, điện ảnh, hội họa…) để thấy sự giữ gìn và sáng tạo.</li>
<li><b>Truyện trinh thám & văn bản thông tin:</b> chuỗi sự kiện, chi tiết manh mối, suy luận logic; cách trình bày thông tin khách quan.</li>
<li><b>Thực hành tiếng Việt:</b> hàm ý, nghĩa tường minh; phương tiện giao tiếp phi ngôn ngữ.</li>
<li><b>Viết:</b> viết truyện ngắn sáng tạo (truyện có yếu tố trinh thám).</li>
</ul>"""},
        {"ten": "[HK2 - Bài 8 & 9] Tiếng nói của lương tri & Đi tới những chân trời mới", "noi_dung": """
<ul>
<li>Văn bản nghị luận xã hội: nhận diện vấn đề, lập luận, thái độ và thông điệp của người viết (gắn với <i>Đấu tranh cho một thế giới hoà bình</i>, <i>Biến đổi khí hậu…</i>).</li>
<li>Văn bản nhật dụng / kí / văn bản đa phương thức: mục đích viết, cách triển khai ý và tác dụng của hình ảnh/số liệu.</li>
<li><b>Viết:</b> viết bài văn nghị luận về một vấn đề cần giải quyết (trong đời sống xã hội).</li>
</ul>"""},
        {"ten": "[HK2 - Bài 10] Những di tích lịch sử và danh thắng", "noi_dung": """
<ul>
<li>Đọc hiểu văn bản thông tin giới thiệu di tích lịch sử, danh lam thắng cảnh: cấu trúc văn bản, thông tin cơ bản và giá trị văn hóa – lịch sử.</li>
<li><b>Viết:</b> viết bài thuyết minh về một danh lam thắng cảnh hay một di tích lịch sử.</li>
<li><b>Nói và nghe:</b> thuyết minh về một danh lam thắng cảnh hay một di tích lịch sử.</li>
</ul>
<div class="vd"><b>Gợi ý dàn ý thuyết minh:</b> Giới thiệu chung & vị trí → Lịch sử / đặc điểm kiến trúc – cảnh quan → Giá trị và cách bảo vệ, phát huy.</div>"""},
    ],
    "anh": [
        # --- HỌC KÌ I (GLOBAL SUCCESS 9 - UNIT 1 → UNIT 6) ---
        {"ten": "[HK1 - Unit 1 & 2] Local Community & City Life", "noi_dung": """
<ul>
<li><b>Unit 1 (Local community):</b> từ vựng nghề/dịch vụ địa phương; từ để hỏi trước động từ nguyên mẫu (<i>Question words before to-infinitives</i>: <i>where/what/how/when to + V</i>); cụm động từ (<i>Phrasal verbs</i>).</li>
<li><b>Unit 2 (City life):</b> từ vựng đời sống đô thị; câu so sánh hơn kém (<i>Double comparatives</i> / so sánh kép); cụm động từ.</li>
</ul>"""},
        {"ten": "[HK1 - Unit 3 & 4] Healthy Living for Teens & Remembering the Past", "noi_dung": """
<ul>
<li><b>Unit 3 (Healthy living for teens):</b> từ vựng sức khỏe, quản lí thời gian, cân bằng học tập – nghỉ ngơi; câu điều kiện loại 1 (<i>First conditional</i>) với <i>unless</i>; động từ khuyết thiếu trong câu điều kiện.</li>
<li><b>Unit 4 (Remembering the past):</b> từ vựng di sản, lối sống quá khứ; cấu trúc <i>wish + past simple</i> (ước điều không có thật ở hiện tại); thì quá khứ tiếp diễn (<i>Past continuous</i>) với <i>when / while</i>.</li>
</ul>"""},
        {"ten": "[HK1 - Unit 5 & 6] Our Experiences & Vietnamese Lifestyle: Then and Now", "noi_dung": """
<ul>
<li><b>Unit 5 (Our experiences):</b> từ vựng trải nghiệm học tập, du lịch, khám phá; thì hiện tại hoàn thành (<i>Present perfect</i>) với <i>for, since, ever, never, yet, already</i>.</li>
<li><b>Unit 6 (Vietnamese lifestyle: then and now):</b> từ vựng sự thay đổi đời sống; động từ theo sau bởi <i>V-ing</i> hoặc <i>to-infinitive</i>; cấu trúc diễn tả thói quen/sự thay đổi.</li>
</ul>"""},
        # --- HỌC KÌ II (GLOBAL SUCCESS 9 - UNIT 7 → UNIT 12) ---
        {"ten": "[HK2 - Unit 7 & 8] Natural Wonders of the World & Tourism", "noi_dung": """
<ul>
<li><b>Unit 7 (Natural wonders of the world):</b> từ vựng kì quan thiên nhiên, bảo vệ môi trường; câu tường thuật dạng câu hỏi Yes/No và Wh- (<i>Reported speech: questions</i>).</li>
<li><b>Unit 8 (Tourism):</b> từ vựng du lịch, điểm đến; mệnh đề quan hệ xác định (<i>Defining relative clauses</i>) với <i>who, whom, which, that, whose, where, when</i>.</li>
</ul>"""},
        {"ten": "[HK2 - Unit 9 & 10] World Englishes & Planet Earth", "noi_dung": """
<ul>
<li><b>Unit 9 (World Englishes):</b> từ vựng biến thể tiếng Anh toàn cầu, từ mượn; mệnh đề quan hệ xác định / không xác định (cách dùng đại từ quan hệ).</li>
<li><b>Unit 10 (Planet Earth):</b> từ vựng hệ sinh thái, biến đổi khí hậu, bảo tồn; mệnh đề quan hệ với <i>which</i> thay cho cả mệnh đề; câu hỏi đuôi / mệnh đề trạng ngữ.</li>
</ul>"""},
        {"ten": "[HK2 - Unit 11 & 12] Electronic Devices & Career Choices", "noi_dung": """
<ul>
<li><b>Unit 11 (Electronic devices):</b> từ vựng thiết bị điện tử thông minh; cấu trúc đề xuất/khuyên nhủ (<i>suggest / advise / recommend + V-ing / that + S + should + V</i>).</li>
<li><b>Unit 12 (Career choices):</b> từ vựng nghề nghiệp, định hướng tương lai; mệnh đề trạng ngữ chỉ nhượng bộ, kết quả và lí do (<i>Adverbial clauses of concession, result, and reason</i>).</li>
</ul>
<div class="vd"><b>Ví dụ liên từ:</b> <i>Although / Though</i> (nhượng bộ) · <i>so…that / such…that</i> (kết quả) · <i>because / since / as</i> (lí do).</div>"""},
    ],
}
# ==============================================================
# 2. NGÂN HÀNG CÂU HỎI TRẮC NGHIỆM  (dap_an: 0=A, 1=B, 2=C, 3=D)
# ==============================================================
CAU_HOI = {
    "toan": {"ten": "Toán", "icon": "📐", "thoi_gian": 15, "cau": [
        {"hoi": "Giá trị của biểu thức √16 + √9 là:", "lua_chon": ["5", "7", "25", "12"], "dap_an": 1, "giai": "√16 = 4, √9 = 3 → 4 + 3 = 7."},
        {"hoi": "Điều kiện xác định của √(x − 3) là:", "lua_chon": ["x > 3", "x ≥ 3", "x ≤ 3", "x ≠ 3"], "dap_an": 1, "giai": "x − 3 ≥ 0 ⇔ x ≥ 3."},
        {"hoi": "Hệ phương trình { x + y = 5 ; x − y = 1 } có nghiệm là:", "lua_chon": ["(3; 2)", "(2; 3)", "(4; 1)", "(1; 4)"], "dap_an": 0, "giai": "Cộng hai phương trình: 2x = 6 → x = 3, y = 2."},
        {"hoi": "Phương trình x² − 5x + 6 = 0 có tập nghiệm là:", "lua_chon": ["{1; 6}", "{−2; −3}", "{2; 3}", "{−1; 6}"], "dap_an": 2, "giai": "Δ = 1 → x = (5 ± 1)/2 → x = 3; x = 2."},
        {"hoi": "Đồ thị hàm số y = ax² đi qua A(2; 8). Giá trị của a là:", "lua_chon": ["4", "2", "1/2", "16"], "dap_an": 1, "giai": "8 = a·4 → a = 2."},
        {"hoi": "Phương trình x² − 7x + 3 = 0 có hai nghiệm x₁, x₂. Tổng x₁ + x₂ bằng:", "lua_chon": ["3", "−7", "7", "−3"], "dap_an": 2, "giai": "Vi-ét: x₁ + x₂ = −b/a = 7."},
        {"hoi": "Hàm số y = (m − 2)x + 1 đồng biến trên ℝ khi:", "lua_chon": ["m < 2", "m > 2", "m = 2", "m ≠ 2"], "dap_an": 1, "giai": "a > 0 ⇔ m − 2 > 0 ⇔ m > 2."},
        {"hoi": "Tam giác ABC vuông tại A có AB = 3 cm, AC = 4 cm. BC bằng:", "lua_chon": ["5 cm", "7 cm", "6 cm", "25 cm"], "dap_an": 0, "giai": "BC² = 9 + 16 = 25 → BC = 5 cm."},
        {"hoi": "Góc nội tiếp chắn nửa đường tròn có số đo là:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn là góc vuông."},
        {"hoi": "Diện tích hình tròn bán kính R = 3 cm là:", "lua_chon": ["6π cm²", "9π cm²", "3π cm²", "12π cm²"], "dap_an": 1, "giai": "S = πR² = 9π cm²."},
        {"hoi": "Thể tích hình trụ có r = 2 cm, h = 5 cm là:", "lua_chon": ["10π cm³", "20π cm³", "40π cm³", "25π cm³"], "dap_an": 1, "giai": "V = πr²h = π·4·5 = 20π cm³."},
        {"hoi": "Đường thẳng y = 2x + 1 song song với đường thẳng:", "lua_chon": ["y = x + 1", "y = −2x + 1", "y = 2x − 3", "y = 2x + 1"], "dap_an": 2, "giai": "Song song ⇔ a = a', b ≠ b'."},
        {"hoi": "Điều kiện xác định của √(x + 3) − 1/(x − 2) là:", "lua_chon": ["x ≥ −3", "x > −3 và x ≠ 2", "x ≥ −3 và x ≠ 2", "x ≠ 2"], "dap_an": 2, "giai": "x + 3 ≥ 0 và x − 2 ≠ 0 ⇔ x ≥ −3 và x ≠ 2."},
        {"hoi": "Giá trị biểu thức √49 − √25 bằng:", "lua_chon": ["2", "4", "24", "−2"], "dap_an": 0, "giai": "√49 − √25 = 7 − 5 = 2."},
        {"hoi": "Trục căn thức ở mẫu của 6/√3 ta được:", "lua_chon": ["6√3", "2√3", "√2", "3√2"], "dap_an": 1, "giai": "6/√3 = 6√3 / 3 = 2√3."},
        {"hoi": "Điểm nào sau đây thuộc đồ thị hàm số y = 2x²?", "lua_chon": ["(−1; −2)", "(2; 4)", "(−2; 8)", "(1; −2)"], "dap_an": 2, "giai": "Thay x = −2 vào y = 2x² được y = 2·(−2)² = 8."},
        {"hoi": "Phương trình nào sau đây vô nghiệm?", "lua_chon": ["x² − 5x + 6 = 0", "x² + 4x + 4 = 0", "x² + 2x + 5 = 0", "2x² − 3x = 0"], "dap_an": 2, "giai": "Với x² + 2x + 5 = 0, Δ' = 1 − 5 = −4 < 0 nên vô nghiệm."},
        {"hoi": "Nếu x² − 5x + m = 0 có một nghiệm bằng 2, nghiệm còn lại là:", "lua_chon": ["3", "−3", "7", "−7"], "dap_an": 0, "giai": "Theo Vi-ét, x₁ + x₂ = 5 → nghiệm còn lại là 5 − 2 = 3."},
        {"hoi": "Cho x² − 6x + 2 = 0 có hai nghiệm x₁, x₂. Giá trị 1/x₁ + 1/x₂ là:", "lua_chon": ["3", "−3", "1/3", "12"], "dap_an": 0, "giai": "1/x₁ + 1/x₂ = (x₁ + x₂)/(x₁x₂) = 6/2 = 3."},
        {"hoi": "Hai số có tổng bằng 8 và tích bằng 15 là:", "lua_chon": ["2 và 6", "3 và 5", "1 và 7", "−3 và −5"], "dap_an": 1, "giai": "Hai số là nghiệm của X² − 8X + 15 = 0 → 3 và 5."},
        {"hoi": "Góc nội tiếp chắn nửa đường tròn có số đo bằng:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn bằng 90°."},
        {"hoi": "Một đường tròn có bán kính R = 5 cm. Độ dài đường tròn đó là:", "lua_chon": ["5π cm", "10π cm", "25π cm", "10 cm"], "dap_an": 1, "giai": "C = 2πR = 2π·5 = 10π cm."},
        {"hoi": "Kì 1 - Căn bậc hai số học của 81 là:", "lua_chon": ["−9", "9", "±9", "81"], "dap_an": 1, "giai": "Căn bậc hai số học của số không âm a là số không âm x sao cho x² = a → 9."},
        {"hoi": "Kì 1 - Giá trị của √((√3 − 2)²) là:", "lua_chon": ["√3 − 2", "2 − √3", "√3 + 2", "−√3 − 2"], "dap_an": 1, "giai": "√(A²) = |A| = |√3 − 2| = 2 − √3 (vì √3 < 2)."},
        {"hoi": "Kì 1 - Điều kiện xác định của √(5 − 2x) là:", "lua_chon": ["x ≥ 5/2", "x ≤ 5/2", "x > 5/2", "x < 5/2"], "dap_an": 1, "giai": "5 − 2x ≥ 0 ⇔ −2x ≥ −5 ⇔ x ≤ 5/2."},
        {"hoi": "Kì 1 - Rút gọn biểu thức √12 + √27 − √3 ta được:", "lua_chon": ["4√3", "2√3", "6√3", "3√3"], "dap_an": 0, "giai": "2√3 + 3√3 − √3 = 4√3."},
        {"hoi": "Kì 1 - Kết quả phép tính √(18 · 2) là:", "lua_chon": ["36", "6", "9", "18"], "dap_an": 1, "giai": "√(18 · 2) = √36 = 6."},
        {"hoi": "Kì 1 - Biểu thức liên hợp của (√5 − 2) là:", "lua_chon": ["√5 − 2", "√5 + 2", "2 − √5", "−√5 − 2"], "dap_an": 1, "giai": "(√5 − 2)(√5 + 2) = 5 − 4 = 1."},
        {"hoi": "Kì 1 - Rút gọn 1/(√3 + √2) bằng:", "lua_chon": ["√3 + √2", "√3 − √2", "√2 − √3", "1"], "dap_an": 1, "giai": "Nhân tử và mẫu với (√3 − √2), mẫu thành 3 − 2 = 1."},
        {"hoi": "Kì 1 - Giá trị của x thỏa mãn √x = 4 là:", "lua_chon": ["x = 2", "x = 8", "x = 16", "x = ±16"], "dap_an": 2, "giai": "x ≥ 0, bình phương hai vế được x = 16."},
        {"hoi": "Kì 1 - Phương trình √(x²) = 5 có nghiệm là:", "lua_chon": ["x = 5", "x = −5", "x = 5 hoặc x = −5", "Vô nghiệm"], "dap_an": 2, "giai": "|x| = 5 ⇔ x = ±5."},
        {"hoi": "Kì 1 - Rút gọn √(20/5) ta được:", "lua_chon": ["4", "2", "√4", "5"], "dap_an": 1, "giai": "√(20/5) = √4 = 2."},
        {"hoi": "Kì 1 - Giá trị của √(0,04) là:", "lua_chon": ["0,2", "0,02", "−0,2", "2"], "dap_an": 0, "giai": "(0,2)² = 0,04 → √(0,04) = 0,2."},
        {"hoi": "Kì 1 - Hàm số nào sau đây là hàm số bậc nhất?", "lua_chon": ["y = 2/x + 1", "y = x² − 1", "y = −3x + 5", "y = 0x + 2"], "dap_an": 2, "giai": "Hàm bậc nhất có dạng y = ax + b với a ≠ 0."},
        {"hoi": "Kì 1 - Hàm số y = (1 − √2)x + 3 là hàm số:", "lua_chon": ["Đồng biến trên ℝ", "Nghịch biến trên ℝ", "Vừa đồng vừa nghịch biến", "Hằng số"], "dap_an": 1, "giai": "1 − √2 < 0 nên hàm số nghịch biến trên ℝ."},
        {"hoi": "Kì 1 - Đồ thị hàm số y = 3x − 6 cắt trục hoành tại điểm có hoành độ là:", "lua_chon": ["x = 2", "x = −2", "x = 6", "x = −6"], "dap_an": 0, "giai": "Cho y = 0: 3x − 6 = 0 ⇔ x = 2."},
        {"hoi": "Kì 1 - Đồ thị hàm số y = −4x + 5 cắt trục tung tại điểm có tung độ là:", "lua_chon": ["−4", "5", "−5", "4"], "dap_an": 1, "giai": "Cắt trục Oy tại (0; b) → tung độ gốc b = 5."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (m + 1)x + 2 và y = 3x − 1 song song khi:", "lua_chon": ["m = 2", "m = −2", "m = 3", "m ≠ 2"], "dap_an": 0, "giai": "a = a' ⇔ m + 1 = 3 ⇔ m = 2 (b ≠ b' thỏa mãn)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = 2x + 1 và y = −1/2 x + 3 quan hệ với nhau thế nào?", "lua_chon": ["Song song", "Trùng nhau", "Vuông góc", "Không cắt nhau"], "dap_an": 2, "giai": "2 · (−1/2) = −1 nên hai đường thẳng vuông góc."},
        {"hoi": "Kì 1 - Điểm M(1; 4) thuộc đường thẳng y = ax + 1 khi a bằng:", "lua_chon": ["3", "5", "4", "1"], "dap_an": 0, "giai": "4 = a·1 + 1 ⇔ a = 3."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = x + 2 với chiều dương trục Ox bằng:", "lua_chon": ["30°", "45°", "60°", "90°"], "dap_an": 1, "giai": "Hệ số góc a = 1 = tan 45° → góc 45°."},
        {"hoi": "Kì 1 - Hệ số góc của đường thẳng y = 5 − 2x là:", "lua_chon": ["5", "2", "−2", "−5"], "dap_an": 2, "giai": "Viết lại thành y = −2x + 5 → hệ số góc a = −2."},
        {"hoi": "Kì 1 - Cặp số (2; −1) là nghiệm của phương trình nào?", "lua_chon": ["x + y = 3", "2x + y = 3", "x − 2y = 0", "3x + y = 4"], "dap_an": 1, "giai": "Thay x = 2, y = −1 vào 2x + y: 2·2 + (−1) = 3."},
        {"hoi": "Kì 1 - Phương trình bậc nhất hai ẩn ax + by = c có bao nhiêu nghiệm?", "lua_chon": ["Vô nghiệm", "Nghiệm duy nhất", "Vô số nghiệm", "Tối đa 2 nghiệm"], "dap_an": 2, "giai": "Phương trình bậc nhất hai ẩn luôn có vô số nghiệm."},
        {"hoi": "Kì 1 - Nghiệm của hệ { 2x + y = 7 ; x − y = 2 } là:", "lua_chon": ["(3; 1)", "(1; 3)", "(2; 3)", "(4; −1)"], "dap_an": 0, "giai": "Cộng hai vế: 3x = 9 → x = 3, suy ra y = 1."},
        {"hoi": "Kì 1 - Hệ phương trình { x + 2y = 5 ; 2x + 4y = 10 } có:", "lua_chon": ["Nghiệm duy nhất", "Vô nghiệm", "Vô số nghiệm", "Hai nghiệm"], "dap_an": 2, "giai": "Phương trình thứ hai gấp đôi phương trình thứ nhất → vô số nghiệm."},
        {"hoi": "Kì 1 - Hệ phương trình { x + y = 3 ; x + y = 5 } có:", "lua_chon": ["Nghiệm duy nhất", "Vô nghiệm", "Vô số nghiệm", "Một cặp nghiệm"], "dap_an": 1, "giai": "Không tồn tại (x; y) thỏa mãn đồng thời tổng bằng 3 và bằng 5."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, sin B bằng:", "lua_chon": ["AB / BC", "AC / BC", "AC / AB", "AB / AC"], "dap_an": 1, "giai": "sin B = đối / huyền = AC / BC."},
        {"hoi": "Kì 1 - Trong tam giác vuông có góc nhọn α, quan hệ giữa sin α và cos (90° − α) là:", "lua_chon": ["sin α = −cos(90° − α)", "sin α = cos(90° − α)", "sin α = tan(90° − α)", "sin α + cos(90° − α) = 1"], "dap_an": 1, "giai": "Hai góc phụ nhau thì sin góc này bằng cos góc kia."},
        {"hoi": "Kì 1 - Giá trị của sin² 35° + cos² 35° bằng:", "lua_chon": ["0", "1", "2", "0,5"], "dap_an": 1, "giai": "Với mọi góc nhọn α, sin² α + cos² α = 1."},
        {"hoi": "Kì 1 - Giá trị của tan 45° + cot 45° là:", "lua_chon": ["1", "2", "0", "√2"], "dap_an": 1, "giai": "tan 45° = 1 và cot 45° = 1 → tổng bằng 2."},
        {"hoi": "Kì 1 - Cho tam giác vuông có cạnh góc vuông 6 cm và 8 cm. Đường cao ứng với cạnh huyền dài:", "lua_chon": ["4,8 cm", "5 cm", "6 cm", "10 cm"], "dap_an": 0, "giai": "Cạnh huyền = 10 cm; a·h = b·c → 10h = 6·8 → h = 4,8 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết BH = 4 cm, CH = 9 cm thì AH bằng:", "lua_chon": ["6 cm", "13 cm", "5 cm", "36 cm"], "dap_an": 0, "giai": "AH² = BH · CH = 4 · 9 = 36 → AH = 6 cm."},
        {"hoi": "Kì 1 - Nếu một đường thẳng vuông góc với bán kính tại điểm nằm trên đường tròn thì đường thẳng đó là:", "lua_chon": ["Đường kính", "Dây cung", "Tiếp tuyến của đường tròn", "Cát tuyến"], "dap_an": 2, "giai": "Dấu hiệu nhận biết tiếp tuyến của đường tròn."},
        {"hoi": "Kì 1 - Hai đường tròn phân biệt có tối đa bao nhiêu tiếp tuyến chung?", "lua_chon": ["1", "2", "3", "4"], "dap_an": 3, "giai": "Khi hai đường tròn ở ngoài nhau có 4 tiếp tuyến chung (2 chung ngoài, 2 chung trong)."},
        {"hoi": "Kì 1 - Hai tiếp tuyến của đường tròn cắt nhau tại một điểm thì:", "lua_chon": ["Bằng nhau", "Song song", "Vuông góc", "Bù nhau"], "dap_an": 0, "giai": "Tính chất hai tiếp tuyến cắt nhau: hai đoạn tiếp tuyến bằng nhau."},
        {"hoi": "Kì 1 - Một dây cung dài 8 cm cách tâm đường tròn bán kính 5 cm một khoảng là:", "lua_chon": ["3 cm", "4 cm", "6 cm", "√41 cm"], "dap_an": 0, "giai": "Nửa dây = 4 cm; khoảng cách d = √(5² − 4²) = 3 cm."},
        {"hoi": "Kì 1 - Số trục đối xứng của một đường tròn là:", "lua_chon": ["1", "2", "4", "Vô số"], "dap_an": 3, "giai": "Mọi đường thẳng đi qua tâm đường tròn đều là trục đối xứng của nó."},
        {"hoi": "Kì 1 - Cho tan α = 2. Giá trị của cot α bằng:", "lua_chon": ["−2", "1/2", "2", "−1/2"], "dap_an": 1, "giai": "tan α · cot α = 1 → cot α = 1/2."},
        {"hoi": "Kì 1 - Một thang dài 5 m tựa vào tường, chân thang cách tường 3 m. Thang chạm tường ở độ cao:", "lua_chon": ["4 m", "8 m", "2 m", "√34 m"], "dap_an": 0, "giai": "Theo định lý Pi-ta-go: h = √(5² − 3²) = 4 m."},
        {"hoi": "Kì 2 - Phương trình nào sau đây là phương trình bậc hai một ẩn?", "lua_chon": ["x³ − 2x + 1 = 0", "2x² + 3x − 1 = 0", "0x² + 4x − 2 = 0", "1/x² + x = 0"], "dap_an": 1, "giai": "Dạng ax² + bx + c = 0 với a ≠ 0 → 2x² + 3x − 1 = 0."},
        {"hoi": "Kì 2 - Biệt thức Δ của phương trình ax² + bx + c = 0 được tính bởi công thức:", "lua_chon": ["b² − 2ac", "b² − 4ac", "4b² − ac", "a² − 4bc"], "dap_an": 1, "giai": "Công thức chuẩn: Δ = b² − 4ac."},
        {"hoi": "Kì 2 - Phương trình x² − 4x + 4 = 0 có:", "lua_chon": ["Hai nghiệm phân biệt", "Nghiệm kép x = 2", "Nghiệm kép x = −2", "Vô nghiệm"], "dap_an": 1, "giai": "(x − 2)² = 0 → nghiệm kép x = 2."},
        {"hoi": "Kì 2 - Phương trình 3x² + 2x − 5 = 0 có dạng a + b + c = 0 nên có một nghiệm là:", "lua_chon": ["x = −1", "x = 1", "x = 5/3", "x = −5/3"], "dap_an": 1, "giai": "3 + 2 − 5 = 0 ⇒ x₁ = 1, x₂ = c/a = −5/3."},
        {"hoi": "Kì 2 - Phương trình 2x² + 5x + 3 = 0 có dạng a − b + c = 0 nên có một nghiệm là:", "lua_chon": ["x = 1", "x = −1", "x = 3/2", "x = −3/2"], "dap_an": 1, "giai": "2 − 5 + 3 = 0 ⇒ x₁ = −1, x₂ = −c/a = −3/2."},
        {"hoi": "Kì 2 - Cho phương trình x² − 3x − 4 = 0 có hai nghiệm x₁, x₂. Tích x₁ · x₂ bằng:", "lua_chon": ["3", "−3", "4", "−4"], "dap_an": 3, "giai": "Theo Vi-ét: x₁ · x₂ = c/a = −4/1 = −4."},
        {"hoi": "Kì 2 - Cho hai nghiệm x₁, x₂ của x² − 4x + 1 = 0. Giá trị x₁² + x₂² là:", "lua_chon": ["14", "16", "18", "12"], "dap_an": 0, "giai": "(x₁ + x₂)² − 2x₁x₂ = 4² − 2·1 = 14."},
        {"hoi": "Kì 2 - Hàm số y = −x² đạt giá trị lớn nhất bằng:", "lua_chon": ["0", "1", "−1", "Không có giá trị lớn nhất"], "dap_an": 0, "giai": "Vì −x² ≤ 0 với mọi x nên giá trị lớn nhất là 0 tại x = 0."},
        {"hoi": "Kì 2 - Parabol (P): y = x² và đường thẳng (d): y = x + 2 cắt nhau tại bao nhiêu điểm?", "lua_chon": ["0 điểm", "1 điểm", "2 điểm", "3 điểm"], "dap_an": 2, "giai": "x² − x − 2 = 0 có Δ = 1 + 8 = 9 > 0 → cắt tại 2 điểm."},
        {"hoi": "Kì 2 - Phương trình trùng phương ax⁴ + bx² + c = 0 thường giải bằng cách:", "lua_chon": ["Chia hai vế cho x²", "Đặt t = x² (t ≥ 0)", "Đặt t = x + 1", "Bình phương hai vế"], "dap_an": 1, "giai": "Đặt t = x² với điều kiện t ≥ 0 để đưa về phương trình bậc hai theo t."},
        {"hoi": "Kì 2 - Phương trình (x − 1)(x + 3) = 0 có tập nghiệm là:", "lua_chon": ["{1; 3}", "{−1; 3}", "{1; −3}", "{−1; −3}"], "dap_an": 2, "giai": "x − 1 = 0 hoặc x + 3 = 0 ⇔ x = 1 hoặc x = −3."},
        {"hoi": "Kì 2 - Góc ở tâm chắn cung 80° có số đo bằng:", "lua_chon": ["40°", "80°", "160°", "100°"], "dap_an": 1, "giai": "Số đo góc ở tâm bằng số đo cung bị chắn (80°)."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn cung 120° có số đo bằng:", "lua_chon": ["30°", "60°", "120°", "240°"], "dap_an": 1, "giai": "Góc nội tiếp bằng nửa số đo cung bị chắn → 120° / 2 = 60°."},
        {"hoi": "Kì 2 - Góc tạo bởi tia tiếp tuyến và dây cung bằng:", "lua_chon": ["Số đo cung bị chắn", "Nửa số đo cung bị chắn", "Gấp đôi cung bị chắn", "90°"], "dap_an": 1, "giai": "Số đo góc tạo bởi tia tiếp tuyến và dây cung bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Tứ giác ABCD nội tiếp đường tròn thì tổng hai góc đối bằng:", "lua_chon": ["90°", "120°", "180°", "360°"], "dap_an": 2, "giai": "Trong tứ giác nội tiếp, tổng hai góc đối diện bằng 180°."},
        {"hoi": "Kì 2 - Tứ giác nội tiếp có góc A = 70°. Góc C đối diện với góc A có số đo là:", "lua_chon": ["70°", "110°", "20°", "290°"], "dap_an": 1, "giai": "Góc C = 180° − 70° = 110°."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R, số đo n° được tính theo công thức:", "lua_chon": ["πRn / 180", "πRn / 360", "2πRn / 180", "πR²n / 360"], "dap_an": 0, "giai": "Công thức độ dài cung tròn: l = (π · R · n) / 180."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R, cung n° là:", "lua_chon": ["πRn / 180", "πR²n / 360", "2πR²n / 360", "πRn / 90"], "dap_an": 1, "giai": "Công thức diện tích hình quạt tròn: S = (π · R² · n) / 360."},
        {"hoi": "Kì 2 - Trong một đường tròn, hai góc nội tiếp cùng chắn một cung thì:", "lua_chon": ["Bù nhau", "Phụ nhau", "Bằng nhau", "Kề bù"], "dap_an": 2, "giai": "Các góc nội tiếp cùng chắn một cung thì bằng nhau."},
        {"hoi": "Kì 2 - Diện tích xung quanh hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["πrh", "2πrh", "πr²h", "2πr(r + h)"], "dap_an": 1, "giai": "Diện tích xung quanh hình trụ bằng chu vi đáy nhân chiều cao: S_xq = 2πrh."},
        {"hoi": "Kì 2 - Diện tích toàn phần của hình trụ có bán kính r, chiều cao h là:", "lua_chon": ["2πrh + πr²", "2πrh + 2πr²", "πr²h + 2πr²", "2πr(h + 2r)"], "dap_an": 1, "giai": "S_tp = S_xq + 2·S_đáy = 2πrh + 2πr²."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 3 cm, đường sinh l = 5 cm. Diện tích xung quanh là:", "lua_chon": ["15π cm²", "30π cm²", "9π cm²", "45π cm²"], "dap_an": 0, "giai": "S_xq = πrl = π · 3 · 5 = 15π cm²."},
        {"hoi": "Kì 2 - Thể tích hình nón có bán kính r = 3 cm, chiều cao h = 4 cm là:", "lua_chon": ["36π cm³", "12π cm³", "48π cm³", "9π cm³"], "dap_an": 1, "giai": "V = (1/3)πr²h = (1/3)π · 9 · 4 = 12π cm³."},
        {"hoi": "Kì 2 - Một hình trụ và một hình nón có cùng bán kính đáy và cùng chiều cao. Thể tích hình trụ gấp mấy lần hình nón?", "lua_chon": ["2 lần", "3 lần", "4 lần", "1/3 lần"], "dap_an": 1, "giai": "V_trụ = πr²h và V_nón = (1/3)πr²h → V_trụ = 3 · V_nón."},
        {"hoi": "Kì 2 - Diện tích mặt cầu có bán kính R là:", "lua_chon": ["πR²", "2πR²", "4πR²", "(4/3)πR³"], "dap_an": 2, "giai": "Công thức diện tích mặt cầu: S = 4πR²."},
        {"hoi": "Kì 2 - Thể tích hình cầu có bán kính R = 3 cm là:", "lua_chon": ["12π cm³", "27π cm³", "36π cm³", "108π cm³"], "dap_an": 2, "giai": "V = (4/3)πR³ = (4/3)π · 27 = 36π cm³."},
        {"hoi": "Kì 2 - Nếu bán kính hình cầu tăng lên gấp đôi thì diện tích mặt cầu tăng lên:", "lua_chon": ["2 lần", "4 lần", "6 lần", "8 lần"], "dap_an": 1, "giai": "S tỉ lệ với R² → R tăng 2 lần thì S tăng 2² = 4 lần."},
        {"hoi": "Kì 2 - Nếu bán kính hình cầu tăng lên gấp đôi thì thể tích hình cầu tăng lên:", "lua_chon": ["2 lần", "4 lần", "6 lần", "8 lần"], "dap_an": 3, "giai": "V tỉ lệ với R³ → R tăng 2 lần thì V tăng 2³ = 8 lần."},
        {"hoi": "Kì 2 - Một hình nón có chiều cao h = 6 cm, bán kính đáy r = 8 cm. Độ dài đường sinh l là:", "lua_chon": ["10 cm", "14 cm", "2 cm", "100 cm"], "dap_an": 0, "giai": "l = √(r² + h²) = √(8² + 6²) = √100 = 10 cm."},
        {"hoi": "Kì 2 - Mặt phẳng cắt hình cầu theo một thiết diện là:", "lua_chon": ["Một tam giác", "Một hình tròn", "Một hình trụ", "Một đoạn thẳng"], "dap_an": 1, "giai": "Mọi mặt phẳng cắt hình cầu đều tạo ra thiết diện là hình tròn."},
        {"hoi": "Kì 2 - Cho phương trình x² − 2mx + m² − 1 = 0. Biệt thức Δ' của phương trình là:", "lua_chon": ["0", "1", "−1", "m²"], "dap_an": 1, "giai": "b' = −m → Δ' = (−m)² − (m² − 1) = 1 > 0 với mọi m."},
        {"hoi": "Kì 2 - Giá trị của biểu thức (√6 + √2) / √2 là:", "lua_chon": ["√3 + 1", "√3 − 1", "2√3", "4"], "dap_an": 0, "giai": "Tách tử: (√6 + √2)/√2 = √3 + 1."},
        {"hoi": "Kì 2 - Hai đường thẳng y = (m² − 1)x + 2 và y = 3x + 2 trùng nhau khi:", "lua_chon": ["m = 2", "m = −2", "m = ±2", "m = 3"], "dap_an": 2, "giai": "b = b' = 2; a = a' ⇔ m² − 1 = 3 ⇔ m² = 4 ⇔ m = ±2."},
        {"hoi": "Kì 2 - Một tứ giác nội tiếp có hai góc đối hơn kém nhau 40°. Số đo hai góc đó là:", "lua_chon": ["110° và 70°", "100° và 60°", "95° và 55°", "120° và 80°"], "dap_an": 0, "giai": "Tổng hai góc đối bằng 180° và hiệu bằng 40° → (180+40)/2 = 110° và 70°."},
        {"hoi": "Kì 2 - Rút gọn √(9 − 4√5) ta được:", "lua_chon": ["√5 − 2", "2 − √5", "√5 + 2", "3 − √5"], "dap_an": 0, "giai": "9 − 4√5 = (√5 − 2)²; vì √5 > 2 nên √((√5 − 2)²) = √5 − 2."},
        {"hoi": "Kì 2 - Cho đường tròn (O; 6 cm) và điểm A sao cho OA = 10 cm. Độ dài tiếp tuyến AB từ A tới (O) là:", "lua_chon": ["8 cm", "4 cm", "√136 cm", "16 cm"], "dap_an": 0, "giai": "Tam giác OBA vuông tại B → AB = √(10² − 6²) = √64 = 8 cm."},
        {"hoi": "Kì 2 - Tìm giá trị nhỏ nhất của biểu thức A = x² − 4x + 7:", "lua_chon": ["3", "7", "4", "−3"], "dap_an": 0, "giai": "A = (x − 2)² + 3 ≥ 3 với mọi x → GTNN là 3 khi x = 2."},
        {"hoi": "Kì 2 - Một chiếc nón lá có đường kính 40 cm (r = 20 cm), đường sinh l = 30 cm. Diện tích xung quanh mặt nón là:", "lua_chon": ["600π cm²", "1200π cm²", "300π cm²", "900π cm²"], "dap_an": 0, "giai": "S_xq = πrl = π · 20 · 30 = 600π cm²."},
        {"hoi": "Kì 1 - Căn bậc hai số học của 144 là:", "lua_chon": ["12", "−12", "±12", "72"], "dap_an": 0, "giai": "12² = 144 và 12 ≥ 0 nên căn bậc hai số học của 144 là 12."},
        {"hoi": "Kì 1 - Giá trị của √(0,09) + √(0,16) bằng:", "lua_chon": ["0,7", "0,25", "0,5", "1,2"], "dap_an": 0, "giai": "0,3 + 0,4 = 0,7."},
        {"hoi": "Kì 1 - Điều kiện xác định của căn thức √(4x − 8) là:", "lua_chon": ["x ≥ 2", "x > 2", "x ≤ 2", "x ≥ −2"], "dap_an": 0, "giai": "4x − 8 ≥ 0 ⇔ 4x ≥ 8 ⇔ x ≥ 2."},
        {"hoi": "Kì 1 - Biểu thức √(6 − 3x) có nghĩa khi nào?", "lua_chon": ["x ≤ 2", "x ≥ 2", "x < 2", "x > 2"], "dap_an": 0, "giai": "6 − 3x ≥ 0 ⇔ 3x ≤ 6 ⇔ x ≤ 2."},
        {"hoi": "Kì 1 - Giá trị của √((2 − √5)²) là:", "lua_chon": ["√5 − 2", "2 − √5", "√5 + 2", "−√5 − 2"], "dap_an": 0, "giai": "Vì √5 > 2 nên |2 − √5| = √5 − 2."},
        {"hoi": "Kì 1 - Giá trị của √((3 − √7)²) là:", "lua_chon": ["3 − √7", "√7 − 3", "3 + √7", "−3 − √7"], "dap_an": 0, "giai": "Vì √7 < 3 nên |3 − √7| = 3 − √7."},
        {"hoi": "Kì 1 - Rút gọn biểu thức √45 − √20 + √5 ta được:", "lua_chon": ["2√5", "4√5", "6√5", "√5"], "dap_an": 0, "giai": "3√5 − 2√5 + √5 = 2√5."},
        {"hoi": "Kì 1 - Rút gọn biểu thức 3√8 − √50 + √18 ta được:", "lua_chon": ["4√2", "2√2", "6√2", "8√2"], "dap_an": 0, "giai": "6√2 − 5√2 + 3√2 = 4√2."},
        {"hoi": "Kì 1 - Kết quả phép tính √(32 · 2) bằng:", "lua_chon": ["8", "16", "64", "4"], "dap_an": 0, "giai": "√(32 · 2) = √64 = 8."},
        {"hoi": "Kì 1 - Kết quả phép tính √(75 / 3) là:", "lua_chon": ["5", "25", "15", "√5"], "dap_an": 0, "giai": "√(75 / 3) = √25 = 5."},
        {"hoi": "Kì 1 - Trục căn thức ở mẫu của phân thức 8 / √2 được kết quả là:", "lua_chon": ["4√2", "8√2", "2√2", "4"], "dap_an": 0, "giai": "8 / √2 = 8√2 / 2 = 4√2."},
        {"hoi": "Kì 1 - Trục căn thức ở mẫu của 12 / (√6 − √2) ta được:", "lua_chon": ["3(√6 + √2)", "3(√6 − √2)", "6(√6 + √2)", "2(√6 + √2)"], "dap_an": 0, "giai": "12(√6 + √2) / (6 − 2) = 12(√6 + √2) / 4 = 3(√6 + √2)."},
        {"hoi": "Kì 1 - Giá trị của biểu thức 2 / (√5 + √3) − 2 / (√5 − √3) bằng:", "lua_chon": ["−2√3", "2√3", "−2√5", "2√5"], "dap_an": 0, "giai": "(√5 − √3) − (√5 + √3) = −2√3."},
        {"hoi": "Kì 1 - Với a > 0, rút gọn biểu thức a · √(9 / a²) ta được:", "lua_chon": ["3", "−3", "3a", "9"], "dap_an": 0, "giai": "Vì a > 0 nên a · (3/a) = 3."},
        {"hoi": "Kì 1 - Với x ≥ 0, rút gọn biểu thức 2√x + 5√x − 3√x ta được:", "lua_chon": ["4√x", "10√x", "4x", "2√x"], "dap_an": 0, "giai": "(2 + 5 − 3)√x = 4√x."},
        {"hoi": "Kì 1 - Với x ≥ 0, rút gọn biểu thức (√x − 2)(√x + 2) ta được:", "lua_chon": ["x − 4", "x + 4", "x − 2", "x² − 4"], "dap_an": 0, "giai": "Hằng đẳng thức: (√x)² − 2² = x − 4."},
        {"hoi": "Kì 1 - Phương trình √(4x) = 6 có nghiệm là:", "lua_chon": ["x = 9", "x = 3", "x = 18", "x = ±9"], "dap_an": 0, "giai": "4x = 36 (x ≥ 0) ⇒ x = 9."},
        {"hoi": "Kì 1 - Tìm x biết √(x² − 4x + 4) = 3:", "lua_chon": ["x = 5 hoặc x = −1", "x = 5", "x = −1", "x = 1 hoặc x = −5"], "dap_an": 0, "giai": "|x − 2| = 3 ⇒ x − 2 = 3 hoặc x − 2 = −3 ⇒ x = 5 hoặc x = −1."},
        {"hoi": "Kì 1 - Rút gọn √(16 + 6√7) ta được:", "lua_chon": ["3 + √7", "√7 − 3", "3 − √7", "4 + √7"], "dap_an": 0, "giai": "16 + 6√7 = (3 + √7)² và 3 + √7 > 0 → 3 + √7."},
        {"hoi": "Kì 1 - Rút gọn √(8 − 2√15) ta được:", "lua_chon": ["√5 − √3", "√5 + √3", "√3 − √5", "4 − √15"], "dap_an": 0, "giai": "8 − 2√15 = (√5 − √3)²; vì √5 > √3 nên kết quả là √5 − √3."},
        {"hoi": "Kì 1 - Hàm số y = (4 − 2m)x + 3 đồng biến trên ℝ khi:", "lua_chon": ["m < 2", "m > 2", "m = 2", "m ≠ 2"], "dap_an": 0, "giai": "Đồng biến khi a > 0 ⇔ 4 − 2m > 0 ⇔ m < 2."},
        {"hoi": "Kì 1 - Hàm số y = (m + 3)x − 1 nghịch biến trên ℝ khi:", "lua_chon": ["m < −3", "m > −3", "m = −3", "m ≠ −3"], "dap_an": 0, "giai": "Nghịch biến khi a < 0 ⇔ m + 3 < 0 ⇔ m < −3."},
        {"hoi": "Kì 1 - Đường thẳng y = 3x + b đi qua điểm M(2; 7). Khi đó b bằng:", "lua_chon": ["1", "13", "−1", "5"], "dap_an": 0, "giai": "7 = 3·2 + b ⇒ b = 1."},
        {"hoi": "Kì 1 - Đường thẳng y = ax − 4 đi qua điểm N(−2; 2). Hệ số a bằng:", "lua_chon": ["−3", "3", "−1", "1"], "dap_an": 0, "giai": "2 = a·(−2) − 4 ⇒ −2a = 6 ⇒ a = −3."},
        {"hoi": "Kì 1 - Đường thẳng y = −2x + 4 cắt trục hoành tại điểm có tọa độ là:", "lua_chon": ["(2; 0)", "(0; 4)", "(−2; 0)", "(4; 0)"], "dap_an": 0, "giai": "Cho y = 0: −2x + 4 = 0 ⇒ x = 2 → điểm (2; 0)."},
        {"hoi": "Kì 1 - Đường thẳng y = 4x − 5 cắt trục tung tại điểm có tọa độ là:", "lua_chon": ["(0; −5)", "(5/4; 0)", "(0; 5)", "(−5; 0)"], "dap_an": 0, "giai": "Cho x = 0: y = −5 → điểm (0; −5)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (2m − 1)x + 3 và y = 5x + 1 song song khi:", "lua_chon": ["m = 3", "m = −3", "m = 2", "m = 1"], "dap_an": 0, "giai": "a = a' ⇔ 2m − 1 = 5 ⇔ m = 3 (b ≠ b' thỏa mãn)."},
        {"hoi": "Kì 1 - Hai đường thẳng y = (k + 2)x − 3 và y = 4x − 3 trùng nhau khi:", "lua_chon": ["k = 2", "k = −2", "k = 4", "k ≠ 2"], "dap_an": 0, "giai": "a = a' và b = b' ⇒ k + 2 = 4 ⇒ k = 2."},
        {"hoi": "Kì 1 - Hai đường thẳng y = 3x − 2 và y = −1/3 x + 1 cắt nhau tại góc nào?", "lua_chon": ["Vuông góc (90°)", "Song song (0°)", "45°", "60°"], "dap_an": 0, "giai": "Tích hai hệ số góc: 3 · (−1/3) = −1 nên vuông góc nhau."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = √3 x + 1 với tia Ox có số đo là:", "lua_chon": ["60°", "30°", "45°", "120°"], "dap_an": 0, "giai": "tan α = √3 ⇒ α = 60°."},
        {"hoi": "Kì 1 - Góc tạo bởi đường thẳng y = (1/√3)x − 2 với tia Ox có số đo là:", "lua_chon": ["30°", "60°", "45°", "90°"], "dap_an": 0, "giai": "tan α = 1/√3 ⇒ α = 30°."},
        {"hoi": "Kì 1 - Đường thẳng y = ax + b đi qua hai điểm A(0; 2) và B(2; 6). Phương trình đường thẳng là:", "lua_chon": ["y = 2x + 2", "y = 3x + 2", "y = 2x − 2", "y = x + 2"], "dap_an": 0, "giai": "Qua (0; 2) ⇒ b = 2; qua (2; 6) ⇒ 2a + 2 = 6 ⇒ a = 2."},
        {"hoi": "Kì 1 - Hệ phương trình { 3x + y = 8 ; 2x − y = 2 } có nghiệm (x; y) là:", "lua_chon": ["(2; 2)", "(3; −1)", "(1; 5)", "(4; −4)"], "dap_an": 0, "giai": "Cộng hai phương trình: 5x = 10 ⇒ x = 2, thay vào ⇒ y = 2."},
        {"hoi": "Kì 1 - Nghiệm của hệ phương trình { x + 3y = 10 ; 2x − 3y = −1 } là:", "lua_chon": ["(3; 7/3)", "(2; 8/3)", "(4; 2)", "(1; 3)"], "dap_an": 0, "giai": "Cộng hai phương trình: 3x = 9 ⇒ x = 3; thay vào x + 3y = 10 ⇒ 3y = 7 ⇒ y = 7/3."},
        {"hoi": "Kì 1 - Hệ phương trình { 4x + 2y = 6 ; 2x + y = 3 } có:", "lua_chon": ["Vô số nghiệm", "Vô nghiệm", "Nghiệm duy nhất", "Hai nghiệm"], "dap_an": 0, "giai": "Chia phương trình đầu cho 2 được 2x + y = 3 trùng phương trình sau → vô số nghiệm."},
        {"hoi": "Kì 1 - Hệ phương trình { 3x − 2y = 4 ; 6x − 4y = 1 } có:", "lua_chon": ["Vô nghiệm", "Nghiệm duy nhất", "Vô số nghiệm", "Một nghiệm"], "dap_an": 0, "giai": "3/6 = (−2)/(−4) ≠ 4/1 nên hệ vô nghiệm."},
        {"hoi": "Kì 1 - Cho hệ { ax + y = 5 ; x + y = 3 } có nghiệm (2; 1). Giá trị của a là:", "lua_chon": ["2", "3", "1", "−2"], "dap_an": 0, "giai": "Thay x = 2, y = 1 vào ax + y = 5: 2a + 1 = 5 ⇒ a = 2."},
        {"hoi": "Kì 1 - Tổng hai số bằng 24, số lớn hơn số bé 6 đơn vị. Hai số đó là:", "lua_chon": ["15 và 9", "14 và 8", "16 và 10", "13 và 7"], "dap_an": 0, "giai": "Số lớn = (24 + 6)/2 = 15, số bé = 15 − 6 = 9."},
        {"hoi": "Kì 1 - Trong tam giác vuông có cạnh góc vuông 9 cm và 12 cm, độ dài cạnh huyền là:", "lua_chon": ["15 cm", "21 cm", "3 cm", "14 cm"], "dap_an": 0, "giai": "BC = √(9² + 12²) = √225 = 15 cm."},
        {"hoi": "Kì 1 - Trong tam giác vuông có cạnh huyền 13 cm và một cạnh góc vuông 5 cm, cạnh góc vuông kia dài:", "lua_chon": ["12 cm", "8 cm", "18 cm", "10 cm"], "dap_an": 0, "giai": "Cạnh góc vuông còn lại = √(13² − 5²) = √144 = 12 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết AB = 8 cm, AC = 6 cm thì AH bằng:", "lua_chon": ["4,8 cm", "10 cm", "7 cm", "3,6 cm"], "dap_an": 0, "giai": "BC = 10 cm; AH = (AB · AC) / BC = (8 · 6) / 10 = 4,8 cm."},
        {"hoi": "Kì 1 - Trong tam giác ABC vuông tại A, đường cao AH. Biết BH = 2 cm, CH = 8 cm thì AB bằng:", "lua_chon": ["√20 cm", "4 cm", "10 cm", "2√2 cm"], "dap_an": 0, "giai": "BC = 10 cm; AB² = BH · BC = 2 · 10 = 20 ⇒ AB = √20 cm."},
        {"hoi": "Kì 1 - Cho tam giác MNP vuông tại M có MN = 6 cm, MP = 8 cm. Giá trị sin P bằng:", "lua_chon": ["3/5", "4/5", "3/4", "4/3"], "dap_an": 0, "giai": "NP = 10 cm; sin P = cạnh đối / huyền = MN / NP = 6 / 10 = 3/5."},
        {"hoi": "Kì 1 - Cho tam giác DEF vuông tại D có DE = 5 cm, DF = 12 cm. Giá trị tan E bằng:", "lua_chon": ["12/5", "5/12", "12/13", "5/13"], "dap_an": 0, "giai": "tan E = đối / kề = DF / DE = 12/5."},
        {"hoi": "Kì 1 - Giá trị của biểu thức sin 25° − cos 65° + tan 45° là:", "lua_chon": ["1", "0", "2", "1 + 2 sin 25°"], "dap_an": 0, "giai": "sin 25° = cos 65° nên hiệu bằng 0; cộng tan 45° = 1 được 1."},
        {"hoi": "Kì 1 - Rút gọn biểu thức cos 40° − sin 50° ta được:", "lua_chon": ["0", "2 cos 40°", "1", "−2 sin 50°"], "dap_an": 0, "giai": "cos 40° = sin 50° (vì 40° + 50° = 90°) nên hiệu bằng 0."},
        {"hoi": "Kì 1 - Biết cos α = 0,6 với α là góc nhọn. Giá trị của sin α là:", "lua_chon": ["0,8", "0,4", "0,36", "1,2"], "dap_an": 0, "giai": "sin² α = 1 − 0,6² = 0,64 ⇒ sin α = 0,8."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 10 cm) và dây CD = 16 cm. Khoảng cách từ O tới dây CD là:", "lua_chon": ["6 cm", "8 cm", "4 cm", "2√41 cm"], "dap_an": 0, "giai": "Nửa dây = 8 cm; d = √(10² − 8²) = 6 cm."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 5 cm), đường thẳng d cách tâm O một khoảng 5 cm. Vị trí tương đối của d và (O) là:", "lua_chon": ["Tiếp xúc nhau", "Cắt nhau", "Không giao nhau", "Đi qua tâm"], "dap_an": 0, "giai": "Khoảng cách d = R = 5 cm nên đường thẳng tiếp xúc với đường tròn."},
        {"hoi": "Kì 1 - Cho đường tròn (O; 4 cm) và đường thẳng a cách O một khoảng 7 cm. Số điểm chung của a và (O) là:", "lua_chon": ["0", "1", "2", "Vô số"], "dap_an": 0, "giai": "Vì d = 7 cm > R = 4 cm nên đường thẳng và đường tròn không giao nhau."},
        {"hoi": "Kì 1 - Hai đường tròn (O; 7 cm) và (O'; 2 cm) có OO' = 5 cm. Hai đường tròn này:", "lua_chon": ["Tiếp xúc trong", "Tiếp xúc ngoài", "Cắt nhau", "Đựng nhau"], "dap_an": 0, "giai": "OO' = 5 cm = 7 − 2 = R − r nên hai đường tròn tiếp xúc trong."},
        {"hoi": "Kì 1 - Hai đường tròn (O; 5 cm) và (O'; 3 cm) có OO' = 6 cm. Số điểm chung của hai đường tròn là:", "lua_chon": ["2", "1", "0", "3"], "dap_an": 0, "giai": "5 − 3 < 6 < 5 + 3 (2 < 6 < 8) nên hai đường tròn cắt nhau tại 2 điểm."},
        {"hoi": "Kì 1 - Từ điểm A nằm ngoài đường tròn (O; R), kẻ hai tiếp tuyến AB, AC (B, C là tiếp điểm). Tia AO là tia phân giác của:", "lua_chon": ["Góc BAC", "Góc ABC", "Góc ACB", "Góc OBC"], "dap_an": 0, "giai": "Theo tính chất hai tiếp tuyến cắt nhau, tia nối từ điểm đó tới tâm là tia phân giác của góc tạo bởi hai tiếp tuyến."},
        {"hoi": "Kì 1 - Một dây cung đi qua tâm của đường tròn bán kính R có độ dài là:", "lua_chon": ["2R", "R", "R/2", "πR"], "dap_an": 0, "giai": "Dây cung đi qua tâm chính là đường kính, có độ dài bằng 2R."},
        {"hoi": "Kì 1 - Trong một đường tròn, đường kính vuông góc với một dây thì:", "lua_chon": ["Đi qua trung điểm của dây ấy", "Chia dây thành hai cung không bằng nhau", "Song song với dây ấy", "Bằng độ dài dây ấy"], "dap_an": 0, "giai": "Định lý vuông góc giữa đường kính và dây: đi qua trung điểm của dây."},
        {"hoi": "Kì 1 - Một cây cột cao 6 m đổ bóng trên mặt đất dài 8 m. Góc nâng của tia nắng mặt trời xấp xỉ:", "lua_chon": ["37°", "53°", "45°", "30°"], "dap_an": 0, "giai": "tan α = 6/8 = 0,75 ⇒ α ≈ 36°52' ≈ 37°."},
        {"hoi": "Kì 2 - Cho hàm số y = 3x². Giá trị của hàm số tại x = −2 là:", "lua_chon": ["12", "−12", "6", "36"], "dap_an": 0, "giai": "y = 3 · (−2)² = 3 · 4 = 12."},
        {"hoi": "Kì 2 - Đồ thị hàm số y = ax² đi qua điểm B(−1; 3). Giá trị của a là:", "lua_chon": ["3", "−3", "1/3", "−1/3"], "dap_an": 0, "giai": "3 = a · (−1)² ⇒ a = 3."},
        {"hoi": "Kì 2 - Với a > 0, đồ thị hàm số y = ax² nằm ở phía nào của trục hoành?", "lua_chon": ["Phía trên trục Ox (trừ gốc O)", "Phía dưới trục Ox", "Trùng với trục Ox", "Bên trái trục Oy"], "dap_an": 0, "giai": "Khi a > 0 thì ax² ≥ 0 với mọi x, dấu '=' xảy ra tại O(0; 0)."},
        {"hoi": "Kì 2 - Với a < 0, hàm số y = ax² đồng biến trên khoảng nào?", "lua_chon": ["x < 0", "x > 0", "Mọi x ∈ ℝ", "x ≠ 0"], "dap_an": 0, "giai": "Khi a < 0, hàm số y = ax² đồng biến khi x < 0 và nghịch biến khi x > 0."},
        {"hoi": "Kì 2 - Phương trình x² − 9 = 0 có tập nghiệm là:", "lua_chon": ["{−3; 3}", "{3}", "{−3}", "{9}"], "dap_an": 0, "giai": "x² = 9 ⇔ x = 3 hoặc x = −3."},
        {"hoi": "Kì 2 - Phương trình 2x² + 7x = 0 có các nghiệm là:", "lua_chon": ["x = 0 và x = −7/2", "x = 0 và x = 7/2", "x = −7/2", "x = 7/2"], "dap_an": 0, "giai": "x(2x + 7) = 0 ⇔ x = 0 hoặc x = −7/2."},
        {"hoi": "Kì 2 - Phương trình x² − 6x + 9 = 0 có:", "lua_chon": ["Nghiệm kép x = 3", "Hai nghiệm phân biệt", "Nghiệm kép x = −3", "Vô nghiệm"], "dap_an": 0, "giai": "(x − 3)² = 0 ⇒ nghiệm kép x = 3."},
        {"hoi": "Kì 2 - Phương trình x² + 2x + 3 = 0 có biệt thức Δ' bằng:", "lua_chon": ["−2", "2", "4", "−4"], "dap_an": 0, "giai": "b' = 1 → Δ' = 1² − 1·3 = −2 < 0 (vô nghiệm)."},
        {"hoi": "Kì 2 - Nếu phương trình ax² + bx + c = 0 (a ≠ 0) có a + b + c = 0 thì hai nghiệm là:", "lua_chon": ["x₁ = 1 và x₂ = c/a", "x₁ = −1 và x₂ = −c/a", "x₁ = 1 và x₂ = −c/a", "x₁ = −1 và x₂ = c/a"], "dap_an": 0, "giai": "Hệ quả Vi-ét khi a + b + c = 0: một nghiệm là 1, nghiệm kia là c/a."},
        {"hoi": "Kì 2 - Nếu phương trình ax² + bx + c = 0 (a ≠ 0) có a − b + c = 0 thì hai nghiệm là:", "lua_chon": ["x₁ = −1 và x₂ = −c/a", "x₁ = 1 và x₂ = c/a", "x₁ = −1 và x₂ = c/a", "x₁ = 1 và x₂ = −c/a"], "dap_an": 0, "giai": "Hệ quả Vi-ét khi a − b + c = 0: một nghiệm là −1, nghiệm kia là −c/a."},
        {"hoi": "Kì 2 - Cho x₁, x₂ là hai nghiệm của phương trình x² − 5x − 6 = 0. Tổng x₁ + x₂ bằng:", "lua_chon": ["5", "−5", "6", "−6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ + x₂ = −b/a = 5."},
        {"hoi": "Kì 2 - Cho x₁, x₂ là hai nghiệm của phương trình 2x² − 8x + 6 = 0. Tích x₁ · x₂ bằng:", "lua_chon": ["3", "4", "−3", "6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ · x₂ = c/a = 6/2 = 3."},
        {"hoi": "Kì 2 - Hai số có tổng bằng 11 và tích bằng 28 là:", "lua_chon": ["4 và 7", "3 và 8", "2 và 9", "5 và 6"], "dap_an": 0, "giai": "Hai số là nghiệm của X² − 11X + 28 = 0 → 4 và 7."},
        {"hoi": "Kì 2 - Phương trình bậc hai có hai nghiệm x₁ = 2 và x₂ = 5 là:", "lua_chon": ["x² − 7x + 10 = 0", "x² + 7x + 10 = 0", "x² − 7x − 10 = 0", "x² + 3x + 10 = 0"], "dap_an": 0, "giai": "S = 7, P = 10 ⇒ phương trình là x² − Sx + P = 0 ⇔ x² − 7x + 10 = 0."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 4x + m = 0 có nghiệm kép:", "lua_chon": ["m = 4", "m = −4", "m = 2", "m = 0"], "dap_an": 0, "giai": "Δ' = (−2)² − m = 4 − m = 0 ⇔ m = 4."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 2x + m = 0 có hai nghiệm phân biệt:", "lua_chon": ["m < 1", "m > 1", "m ≤ 1", "m ≥ 1"], "dap_an": 0, "giai": "Δ' = 1 − m > 0 ⇔ m < 1."},
        {"hoi": "Kì 2 - Tìm m để phương trình x² − 6x + m = 0 vô nghiệm:", "lua_chon": ["m > 9", "m < 9", "m = 9", "m ≥ 9"], "dap_an": 0, "giai": "Δ' = 9 − m < 0 ⇔ m > 9."},
        {"hoi": "Kì 2 - Phương trình (x² − 1)(x² − 4) = 0 có bao nhiêu nghiệm thực?", "lua_chon": ["4 nghiệm", "2 nghiệm", "3 nghiệm", "1 nghiệm"], "dap_an": 0, "giai": "x = ±1 và x = ±2 → 4 nghiệm phân biệt."},
        {"hoi": "Kì 2 - Phương trình x² − 2(m + 1)x + m² + 2m = 0 có hai nghiệm là:", "lua_chon": ["x₁ = m và x₂ = m + 2", "x₁ = −m và x₂ = m + 2", "x₁ = m và x₂ = −m", "x₁ = 1 và x₂ = m"], "dap_an": 0, "giai": "Δ' = (m + 1)² − (m² + 2m) = 1 ⇒ x = (m + 1) ± 1 → x = m và x = m + 2."},
        {"hoi": "Kì 2 - Một mảnh vườn hình chữ nhật có chu vi 48 m, diện tích 135 m². Chiều dài và chiều rộng mảnh vườn là:", "lua_chon": ["15 m và 9 m", "18 m và 6 m", "14 m và 10 m", "16 m và 8 m"], "dap_an": 0, "giai": "Nửa chu vi = 24 m, tích = 135 m² → nghiệm của X² − 24X + 135 = 0 là 15 và 9."},
        {"hoi": "Kì 2 - Số đo của góc nội tiếp bằng:", "lua_chon": ["Nửa số đo cung bị chắn", "Bằng số đo cung bị chắn", "Gấp đôi số đo cung bị chắn", "180° trừ cung bị chắn"], "dap_an": 0, "giai": "Định lý về góc nội tiếp: số đo góc nội tiếp bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Trong một đường tròn, góc nội tiếp và góc ở tâm cùng chắn một cung thì:", "lua_chon": ["Góc nội tiếp bằng nửa góc ở tâm", "Góc nội tiếp bằng góc ở tâm", "Góc nội tiếp gấp đôi góc ở tâm", "Hai góc bù nhau"], "dap_an": 0, "giai": "Góc ở tâm bằng số đo cung, góc nội tiếp bằng nửa số đo cung đó."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn cung 96° có số đo bằng:", "lua_chon": ["48°", "96°", "192°", "84°"], "dap_an": 0, "giai": "96° / 2 = 48°."},
        {"hoi": "Kì 2 - Cho đường tròn (O) có góc ở tâm AOB bằng 110°. Góc nội tiếp ACB cùng chắn cung AB bằng:", "lua_chon": ["55°", "110°", "220°", "70°"], "dap_an": 0, "giai": "Góc nội tiếp ACB = (1/2) góc ở tâm AOB = 110° / 2 = 55°."},
        {"hoi": "Kì 2 - Hai góc nội tiếp bằng nhau trong một đường tròn thì chắn:", "lua_chon": ["Hai cung bằng nhau", "Hai cung phụ nhau", "Cùng một cung", "Hai cung bù nhau"], "dap_an": 0, "giai": "Trong một đường tròn, hai góc nội tiếp bằng nhau chắn hai cung bằng nhau."},
        {"hoi": "Kì 2 - Góc tạo bởi tia tiếp tuyến và dây cung có đỉnh nằm ở đâu?", "lua_chon": ["Trên đường tròn", "Tại tâm đường tròn", "Bên trong đường tròn", "Bên ngoài đường tròn"], "dap_an": 0, "giai": "Đỉnh của góc tạo bởi tia tiếp tuyến và dây cung nằm trên đường tròn."},
        {"hoi": "Kì 2 - Góc có đỉnh ở bên trong đường tròn có số đo bằng:", "lua_chon": ["Nửa tổng số đo hai cung bị chắn", "Nửa hiệu số đo hai cung bị chắn", "Tổng số đo hai cung bị chắn", "Hiệu số đo hai cung bị chắn"], "dap_an": 0, "giai": "Số đo góc có đỉnh bên trong đường tròn bằng nửa tổng số đo hai cung bị chắn."},
        {"hoi": "Kì 2 - Góc có đỉnh ở bên ngoài đường tròn có số đo bằng:", "lua_chon": ["Nửa hiệu số đo hai cung bị chắn", "Nửa tổng số đo hai cung bị chắn", "Hiệu số đo hai cung bị chắn", "Tổng số đo hai cung bị chắn"], "dap_an": 0, "giai": "Số đo góc có đỉnh bên ngoài đường tròn bằng nửa hiệu số đo hai cung bị chắn."},
        {"hoi": "Kì 2 - Một tứ giác nội tiếp đường tròn nếu:", "lua_chon": ["Bốn đỉnh của tứ giác cùng nằm trên một đường tròn", "Tứ giác có hai cạnh song song", "Tứ giác có bốn cạnh bằng nhau", "Tứ giác có hai góc vuông"], "dap_an": 0, "giai": "Định nghĩa tứ giác nội tiếp đường tròn: có cả 4 đỉnh nằm trên một đường tròn."},
        {"hoi": "Kì 2 - Tứ giác ABCD nội tiếp có góc A = 80°, góc B = 100°. Số đo góc C và góc D lần lượt là:", "lua_chon": ["100° và 80°", "80° và 100°", "90° và 90°", "110° và 70°"], "dap_an": 0, "giai": "Góc C = 180° − 80° = 100°; góc D = 180° − 100° = 80°."},
        {"hoi": "Kì 2 - Hình nào sau đây luôn nội tiếp được một đường tròn?", "lua_chon": ["Hình chữ nhật", "Hình bình hành bất kì", "Hình thoi bất kì", "Hình thang thường"], "dap_an": 0, "giai": "Hình chữ nhật có giao điểm hai đường chéo cách đều 4 đỉnh nên luôn nội tiếp đường tròn."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R = 9 cm, số đo cung là 40° bằng:", "lua_chon": ["2π cm", "4π cm", "9π cm", "18π cm"], "dap_an": 0, "giai": "l = (π · 9 · 40) / 180 = 2π cm."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R = 4 cm, góc ở tâm 45° là:", "lua_chon": ["2π cm²", "4π cm²", "8π cm²", "π cm²"], "dap_an": 0, "giai": "S = (π · 16 · 45) / 360 = 2π cm²."},
        {"hoi": "Kì 2 - Một hình trụ có bán kính đáy r = 5 cm, chiều cao h = 6 cm. Thể tích hình trụ là:", "lua_chon": ["150π cm³", "60π cm³", "30π cm³", "75π cm³"], "dap_an": 0, "giai": "V = πr²h = π · 25 · 6 = 150π cm³."},
        {"hoi": "Kì 2 - Một hình trụ có diện tích xung quanh 80π cm², chiều cao h = 8 cm. Bán kính đáy r là:", "lua_chon": ["5 cm", "10 cm", "4 cm", "8 cm"], "dap_an": 0, "giai": "S_xq = 2πrh ⇒ 80π = 2π · r · 8 ⇒ 16r = 80 ⇒ r = 5 cm."},
        {"hoi": "Kì 2 - Một hình trụ có bán kính đáy r = 3 cm, chiều cao h = 7 cm. Diện tích toàn phần là:", "lua_chon": ["60π cm²", "42π cm²", "51π cm²", "21π cm²"], "dap_an": 0, "giai": "S_tp = 2πrh + 2πr² = 42π + 18π = 60π cm²."},
        {"hoi": "Kì 2 - Công thức tính thể tích hình nón có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = (1/3)πr²h", "V = πr²h", "V = (4/3)πr³", "V = πrl"], "dap_an": 0, "giai": "Thể tích hình nón bằng một phần ba diện tích đáy nhân chiều cao."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 5 cm, chiều cao h = 12 cm. Diện tích xung quanh là:", "lua_chon": ["65π cm²", "60π cm²", "130π cm²", "25π cm²"], "dap_an": 0, "giai": "l = √(5² + 12²) = 13 cm ⇒ S_xq = πrl = π · 5 · 13 = 65π cm²."},
        {"hoi": "Kì 2 - Một hình nón có bán kính đáy r = 6 cm, chiều cao h = 5 cm. Thể tích hình nón là:", "lua_chon": ["60π cm³", "180π cm³", "30π cm³", "120π cm³"], "dap_an": 0, "giai": "V = (1/3)π · 36 · 5 = 60π cm³."},
        {"hoi": "Kì 2 - Một quả bóng hình cầu có bán kính R = 10 cm. Diện tích mặt ngoài quả bóng là:", "lua_chon": ["400π cm²", "100π cm²", "200π cm²", "800π cm²"], "dap_an": 0, "giai": "S = 4πR² = 4π · 100 = 400π cm²."},
        {"hoi": "Kì 2 - Thể tích hình cầu có đường kính 6 cm là:", "lua_chon": ["36π cm³", "288π cm³", "144π cm³", "12π cm³"], "dap_an": 0, "giai": "R = 3 cm ⇒ V = (4/3)π · 3³ = 36π cm³."},
        {"hoi": "Kì 2 - Khi quay một tam giác vuông quanh một cạnh góc vuông cố định ta được hình gì?", "lua_chon": ["Hình nón", "Hình trụ", "Hình cầu", "Hình chóp"], "dap_an": 0, "giai": "Quay tam giác vuông quanh một cạnh góc vuông tạo thành hình nón."},
        {"hoi": "Kì 2 - Khi quay một hình chữ nhật quanh một cạnh cố định ta được hình gì?", "lua_chon": ["Hình trụ", "Hình nón", "Hình cầu", "Hình hộp"], "dap_an": 0, "giai": "Quay hình chữ nhật quanh một cạnh cố định tạo thành hình trụ."},
        {"hoi": "Kì 1 - Giá trị của biểu thức √(64) − √(36) + √(9) là:", "lua_chon": ["5", "11", "7", "1"], "dap_an": 0, "giai": "8 − 6 + 3 = 5."},
        {"hoi": "Kì 2 - Cho phương trình x² + 5x + 6 = 0 có hai nghiệm x₁, x₂. Tổng x₁ + x₂ và tích x₁·x₂ lần lượt là:", "lua_chon": ["−5 và 6", "5 và 6", "−5 và −6", "5 và −6"], "dap_an": 0, "giai": "Theo Vi-ét: x₁ + x₂ = −b/a = −5 và x₁·x₂ = c/a = 6."},
        {"hoi": "Kì 2 - Một đường tròn bán kính R = 8 cm có diện tích là:", "lua_chon": ["64π cm²", "16π cm²", "32π cm²", "128π cm²"], "dap_an": 0, "giai": "S = πR² = π · 8² = 64π cm²."},
    ]},
    "van": {"ten": "Ngữ văn", "icon": "📖", "thoi_gian": 15, "cau": [
{"hoi": "Kì 1 - Trong truyện ngắn hiện đại, tình huống truyện có vai trò gì?", "lua_chon": ["Làm câu chuyện dài thêm", "Tạo bước ngoặt để bộc lộ bản chất nhân vật và tư tưởng chủ đề", "Thay thế phần mở đầu", "Chỉ dùng để miêu tả thiên nhiên"], "dap_an": 1, "giai": "Tình huống truyện cô đọng, giàu kịch tính giúp nhân vật bộc lộ tính cách và làm nổi bật chủ đề."},
        {"hoi": "Kì 1 - Người kể chuyện ngôi thứ ba (ẩn danh) thường có ưu điểm gì?", "lua_chon": ["Chỉ biết suy nghĩ của một nhân vật", "Linh hoạt quan sát nhiều tuyến nhân vật và sự kiện khách quan", "Không thể miêu tả hành động", "Luôn kể theo trình tự ngược"], "dap_an": 1, "giai": "Ngôi thứ ba giúp bao quát rộng, linh hoạt và giữ độ khách quan cho câu chuyện."},
        {"hoi": "Kì 1 - Yếu tố nào giúp phân biệt văn bản thông tin với văn bản nghị luận?", "lua_chon": ["Văn bản thông tin cung cấp tri thức khách quan; văn bản nghị luận nêu ý kiến, lí lẽ và dẫn chứng thuyết phục", "Văn bản thông tin luôn có vần điệu", "Văn bản nghị luận không có luận điểm", "Hai loại văn bản hoàn toàn giống nhau"], "dap_an": 0, "giai": "Văn bản thông tin chú trọng thông tin chính xác, rõ ràng; văn bản nghị luận chú trọng thuyết phục bằng lập luận."},
        {"hoi": "Kì 1 - Trong văn bản thông tin, cước chú hoặc tài liệu tham khảo có tác dụng gì?", "lua_chon": ["Trang trí cho đẹp trang giấy", "Tăng tính xác thực, minh bạch và giúp người đọc tra cứu nguồn tin", "Thay thế phần sa pô", "Làm gián đoạn mạch đọc"], "dap_an": 1, "giai": "Cước chú và nguồn dẫn giúp kiểm chứng thông tin và mở rộng tri thức."},
        {"hoi": "Kì 1 - Khi đọc hiểu văn bản thông tin có sử dụng bảng biểu hoặc số liệu, ta cần chú ý điều gì?", "lua_chon": ["Bỏ qua số liệu vì khó nhớ", "Đọc kĩ đơn vị đo, xu hướng tăng giảm và mối liên hệ với nội dung chính", "Chỉ xem màu sắc của bảng", "Tự sửa số liệu cho tròn"], "dap_an": 1, "giai": "Hiểu đúng số liệu, đơn vị và xu hướng giúp nắm vững thông tin cốt lõi."},
        {"hoi": "Kì 1 - Điệp ngữ cách quãng có đặc điểm gì?", "lua_chon": ["Lặp lại liên tiếp ngay cạnh nhau", "Lặp lại một từ hoặc cụm từ cách nhau một vài từ ngữ khác", "Chỉ xuất hiện ở cuối mỗi khổ thơ", "Không tạo hiệu quả nhấn mạnh"], "dap_an": 1, "giai": "Điệp ngữ cách quãng lặp lại từ/cụm từ có xen kẽ từ ngữ khác để nhấn mạnh và tạo nhịp."},
        {"hoi": "Kì 1 - Điệp ngữ nối tiếp (điệp ngữ vòng) thường có dạng như thế nào?", "lua_chon": ["Từ cuối câu/vế trước được lặp lại ở đầu câu/vế sau", "Lặp lại ở giữa câu", "Chỉ dùng trong văn xuôi", "Luôn đi kèm dấu chấm than"], "dap_an": 0, "giai": "Điệp ngữ nối tiếp tạo sự liên kết chặt chẽ và gợi cảm giác tiếp nối liên tục."},
        {"hoi": "Kì 1 - Biện pháp đảo ngữ được sử dụng nhằm mục đích chính là gì?", "lua_chon": ["Làm sai ngữ pháp tiếng Việt", "Nhấn mạnh đặc điểm, trạng thái của sự vật và làm câu/thơ sinh động hơn", "Giảm số lượng từ trong câu", "Tránh sử dụng tính từ"], "dap_an": 1, "giai": "Đảo trật tự cú pháp giúp thu hút sự chú ý vào thành phần được đảo lên trước."},
        {"hoi": "Kì 1 - Câu hỏi tu từ thường dùng để:", "lua_chon": ["Hỏi lấy thông tin thực tế", "Khẳng định hoặc phủ định một ý kiến, bộc lộ cảm xúc mà không cần người nghe trả lời", "Kiểm tra trí nhớ người đọc", "Mở đầu cho cuộc phỏng vấn"], "dap_an": 1, "giai": "Câu hỏi tu từ mang sắc thái biểu cảm và khẳng định/phủ định ngầm."},
        {"hoi": "Kì 1 - Trong câu: \"Lòng mẹ bao la như biển Thái Bình\", từ \"như\" giữ vai trò gì?", "lua_chon": ["Quan hệ từ chỉ nguyên nhân", "Từ so sánh trong biện pháp tu từ so sánh", "Khởi ngữ", "Thành phần phụ chú"], "dap_an": 1, "giai": "'Như' là từ so sánh nối vế được so sánh với vế so sánh."},
        {"hoi": "Kì 1 - Thành phần gọi – đáp dùng để làm gì?", "lua_chon": ["Giải thích từ khó", "Mở đầu hoặc duy trì cuộc thoại, thể hiện thái độ giao tiếp", "Nêu đề tài của câu", "Thay thế vị ngữ"], "dap_an": 1, "giai": "Thành phần gọi – đáp hướng tới người đối thoại để bắt đầu hoặc giữ mạch giao tiếp."},
        {"hoi": "Kì 1 - Trong câu: \"Thưa cô, em xin phép trả lời câu hỏi ạ\", cụm từ \"Thưa cô\" là:", "lua_chon": ["Thành phần gọi – đáp", "Khởi ngữ", "Thành phần tình thái", "Thành phần phụ chú"], "dap_an": 0, "giai": "'Thưa cô' là lời gọi thể hiện sự lễ phép khi giao tiếp."},
        {"hoi": "Kì 1 - Từ ngữ nào dưới đây thường dùng làm thành phần tình thái?", "lua_chon": ["Chắc chắn, hình như, có lẽ", "A, ôi, than ôi", "Vâng, dạ, thưa", "Này, ơi"], "dap_an": 0, "giai": "Các từ như 'chắc chắn', 'hình như', 'có lẽ' biểu thị mức độ tin cậy của sự việc."},
        {"hoi": "Kì 1 - Phép liên tưởng trong liên kết câu dựa trên cơ sở nào?", "lua_chon": ["Lặp nguyên văn từ ngữ", "Liên kết các từ ngữ cùng trường nghĩa hoặc có quan hệ gần gũi về ý nghĩa/thực tế", "Chỉ dùng liên từ 'và', 'nhưng'", "Đảo ngược trật tự các câu"], "dap_an": 1, "giai": "Phép liên tưởng dùng từ ngữ có mối liên hệ ý nghĩa, trường từ vựng để gắn kết câu."},
        {"hoi": "Kì 1 - Đoạn văn: \"Mùa thu Hà Nội thật đẹp. Gió heo may khẽ lướt qua từng hàng cây cổ thụ\" sử dụng phép liên kết nào nổi bật?", "lua_chon": ["Phép lặp", "Phép liên tưởng (trường từ vựng mùa thu)", "Phép nối", "Không có liên kết"], "dap_an": 1, "giai": "'Mùa thu Hà Nội', 'gió heo may', 'hàng cây cổ thụ' gợi liên tưởng thống nhất về bức tranh mùa thu."},
        {"hoi": "Kì 1 - Khi viết đoạn văn nghị luận xã hội, lỗi \"lạc đề\" xảy ra khi nào?", "lua_chon": ["Dẫn chứng quá ngắn gọn", "Nội dung đoạn văn không tập trung giải quyết đúng vấn đề nghị luận đặt ra", "Sử dụng câu ghép", "Có sử dụng biện pháp so sánh"], "dap_an": 1, "giai": "Lạc đề là viết lệch hoặc không bám sát trọng tâm vấn đề cần bàn luận."},
        {"hoi": "Kì 1 - Trong nghị luận xã hội, giải pháp đề xuất cần đảm bảo yếu tố nào?", "lua_chon": ["Mơ hồ, chung chung", "Thiết thực, khả thi và gắn với nguyên nhân của vấn đề", "Chỉ đổ lỗi cho hoàn cảnh", "Không cần liên hệ thực tế"], "dap_an": 1, "giai": "Giải pháp thuyết phục phải cụ thể, khả thi và giải quyết trúng nguyên nhân."},
        {"hoi": "Kì 1 - Khi bàn về một hiện tượng đời sống có cả mặt tích cực và hạn chế, người viết cần:", "lua_chon": ["Chỉ nêu một phía cực đoan", "Nhìn nhận khách quan, toàn diện cả lợi ích và mặt trái/hạn chế", "Bỏ qua thực tế", "Dùng lời lẽ mỉa mai cá nhân"], "dap_an": 1, "giai": "Cách tiếp cận hai chiều, khách quan giúp lập luận sâu sắc và đáng tin cậy."},
        {"hoi": "Kì 1 - Trong bài nghị luận văn học về một nhân vật, luận điểm nào thường cần làm rõ?", "lua_chon": ["Giá bìa của cuốn sách", "Phẩm chất, tính cách, diễn biến tâm lí và ý nghĩa của nhân vật qua các chi tiết tiêu biểu", "Số trang in của tác phẩm", "Tên nhà in"], "dap_an": 1, "giai": "Phân tích nhân vật cần bám vào hành động, lời nói, tâm lí và nghệ thuật khắc họa."},
        {"hoi": "Kì 1 - Nhận xét \"Nghệ thuật xây dựng nhân vật sinh động, ngôn ngữ giàu hình ảnh\" thuộc phần nào trong phân tích tác phẩm?", "lua_chon": ["Khía cạnh nghệ thuật của vấn đề nghị luận", "Thông tin hành chính", "Danh mục từ điển", "Tóm tắt tiểu sử"], "dap_an": 0, "giai": "Đây là nhận định về phương diện nghệ thuật góp phần làm nổi bật nội dung."},
        {"hoi": "Kì 1 - Dấu ngoặc kép trong câu: \"Bác Hồ từng căn dặn: 'Non sông Việt Nam có trở nên tươi đẹp hay không...'\" dùng để:", "lua_chon": ["Đánh dấu lời dẫn trực tiếp", "Tách trạng ngữ", "Đánh dấu câu hỏi", "Kết thúc đoạn văn"], "dap_an": 0, "giai": "Dấu ngoặc kép đánh dấu lời nói trực tiếp được trích dẫn nguyên văn."},
        {"hoi": "Kì 1 - Dấu ngoặc kép còn có tác dụng nào sau đây?", "lua_chon": ["Đánh dấu từ ngữ được hiểu theo nghĩa đặc biệt, mỉa mai hoặc tên tác phẩm/báo chí", "Thay thế dấu chấm hết câu", "Ngăn cách chủ ngữ và vị ngữ", "Đánh dấu câu cảm thán"], "dap_an": 0, "giai": "Dấu ngoặc kép thường đánh dấu từ ngữ mang sắc thái đặc biệt hoặc tên gọi riêng."},
        {"hoi": "Kì 1 - Dấu gạch ngang trong câu: \"Lan – lớp trưởng lớp 9A – luôn gương mẫu trong học tập\" có tác dụng:", "lua_chon": ["Đánh dấu bộ phận chú thích/phụ chú trong câu", "Thay thế dấu chấm hỏi", "Nối hai câu độc lập không quan hệ", "Đánh dấu từ mượn"], "dap_an": 0, "giai": "Hai dấu gạch ngang tách thành phần phụ chú giải thích thêm về 'Lan'."},
        {"hoi": "Kì 1 - Khi đọc hiểu một văn bản truyện, câu hỏi \"Nhân vật chính bộc lộ phẩm chất gì qua chi tiết...?\" yêu cầu ta:", "lua_chon": ["Đoán mò ngẫu nhiên", "Chỉ ra ý nghĩa của chi tiết và suy luận phẩm chất nhân vật một cách hợp lí", "Chép lại toàn bộ đoạn văn", "Đổi tên nhân vật"], "dap_an": 1, "giai": "Cần kết nối chi tiết cụ thể trong văn bản với phẩm chất, thái độ của nhân vật."},
        {"hoi": "Kì 1 - Thông điệp của một văn bản văn học thường được rút ra từ đâu?", "lua_chon": ["Chỉ từ nhan đề", "Từ hệ thống sự kiện, nhân vật, hình ảnh và tư tưởng mà tác giả gửi gắm", "Từ số lượng câu văn", "Từ trang mục lục"], "dap_an": 1, "giai": "Thông điệp là bài học, tư tưởng sâu sắc kết tinh từ toàn bộ nội dung và nghệ thuật tác phẩm."},
        {"hoi": "Kì 1 - Khi trả lời câu hỏi đọc hiểu \"Em có đồng tình với quan điểm của tác giả không? Vì sao?\", cách làm tốt nhất là:", "lua_chon": ["Chỉ ghi 'Có' hoặc 'Không'", "Nêu rõ quan điểm (đồng tình/không đồng tình/đồng tình một phần) và đưa ra lí lẽ thuyết phục, hợp lí", "Viết lan man ngoài chủ đề", "Sao chép nguyên văn câu cuối"], "dap_an": 1, "giai": "Câu hỏi nêu ý kiến cần thái độ rõ ràng kèm lí giải chặt chẽ, nhân văn."},
        {"hoi": "Kì 1 - Từ \"ngọt\" trong \"lời nói ngọt ngào\" thuộc loại nghĩa nào?", "lua_chon": ["Nghĩa gốc", "Nghĩa chuyển (ẩn dụ chuyển đổi cảm giác)", "Từ đồng âm", "Từ Hán Việt"], "dap_an": 1, "giai": "'Ngọt' vốn chỉ vị giác, chuyển sang chỉ lời nói dễ nghe, dịu dàng là ẩn dụ chuyển đổi cảm giác."},
        {"hoi": "Kì 1 - Từ \"tay\" trong \"tay vợt xuất sắc\" là hiện tượng:", "lua_chon": ["Từ đồng âm", "Từ chuyển nghĩa (hoán dụ chỉ người chơi thể thao)", "Nghĩa gốc", "Từ láy"], "dap_an": 1, "giai": "'Tay vợt' dùng bộ phận/vật gắn với hoạt động để chỉ người chơi môn thể thao đó."},
        {"hoi": "Kì 1 - Hiện tượng đồng âm khác với từ nhiều nghĩa ở điểm nào?", "lua_chon": ["Từ đồng âm có các nghĩa không liên quan đến nhau; từ nhiều nghĩa có mối liên hệ từ nghĩa gốc", "Từ đồng âm viết khác nhau", "Từ nhiều nghĩa không có nghĩa gốc", "Không có sự khác biệt"], "dap_an": 0, "giai": "Từ nhiều nghĩa có sự liên kết nội tại giữa nghĩa gốc và nghĩa chuyển; từ đồng âm trùng âm nhưng khác nghĩa hẳn."},
        {"hoi": "Kì 1 - Cặp từ nào sau đây là từ đồng âm?", "lua_chon": ["Đường (con đường) – đường (chất ngọt)", "Mũi (bộ phận cơ thể) – mũi (mũi thuyền)", "Chân (chân người) – chân (chân núi)", "Sáng (ánh sáng) – sáng (buổi sáng)"], "dap_an": 0, "giai": "'Đường' (đường đi) và 'đường' (gia vị) là hai từ đồng âm khác nghĩa, không liên hệ nguồn gốc."},
        {"hoi": "Kì 1 - Trong thơ ca, việc dùng từ ngữ gợi hình, gợi cảm giúp ích gì?", "lua_chon": ["Làm câu thơ khó hiểu hơn", "Tái hiện rõ nét hình ảnh, âm thanh, sắc thái và khơi gợi cảm xúc thẩm mĩ", "Giảm tính nhạc của bài thơ", "Thay thế mạch cảm xúc"], "dap_an": 1, "giai": "Từ gợi hình, gợi cảm làm tăng sức biểu đạt, giúp người đọc hình dung và rung động sâu hơn."},
        {"hoi": "Kì 1 - Nhịp thơ có vai trò gì trong việc thể hiện nội dung bài thơ?", "lua_chon": ["Chỉ để trang trí hình thức", "Góp phần diễn tả tâm trạng, nhịp điệu cảm xúc và tạo nhạc tính cho bài thơ", "Không liên quan đến cảm xúc", "Chỉ có ở thơ tự do"], "dap_an": 1, "giai": "Nhịp thơ linh hoạt hoặc dồn dập thường gắn chặt với trạng thái tâm lí của nhân vật trữ tình."},
        {"hoi": "Kì 1 - Hình ảnh thơ mang tính biểu tượng thường có đặc điểm gì?", "lua_chon": ["Chỉ mang nghĩa đen đơn thuần", "Chứa đựng tầng ý nghĩa sâu xa, khái quát về tư tưởng hoặc tâm trạng của tác giả", "Không có giá trị gợi liên tưởng", "Chỉ dùng trong văn xuôi"], "dap_an": 1, "giai": "Hình ảnh biểu tượng kết tinh nhiều tầng nghĩa, làm giàu chiều sâu tư tưởng cho câu thơ."},
        {"hoi": "Kì 1 - Khi tóm tắt một văn bản tự sự, yêu cầu quan trọng nhất là gì?", "lua_chon": ["Kể thêm tình tiết mới", "Trình bày ngắn gọn, trung thành với cốt truyện, giữ đúng sự kiện chính và nhân vật quan trọng", "Chép lại nguyên văn từng câu", "Bỏ qua kết thúc truyện"], "dap_an": 1, "giai": "Tóm tắt cần ngắn gọn, cô đọng nhưng đủ ý chính và đúng bản chất văn bản."},
        {"hoi": "Kì 1 - Trong văn bản nghị luận, nếu thiếu dẫn chứng hoặc dẫn chứng không phù hợp sẽ dẫn đến hậu quả gì?", "lua_chon": ["Bài viết thêm sinh động", "Lập luận thiếu sức thuyết phục, dễ bị cho là suy đoán chủ quan", "Tăng tính khách quan", "Mở rộng được luận điểm"], "dap_an": 1, "giai": "Dẫn chứng là cơ sở thực tế củng cố lí lẽ; thiếu hoặc sai lệch sẽ làm giảm sức thuyết phục."},
        {"hoi": "Kì 1 - Câu ghép \"Tuy đường xa và trời tối, nhưng các chiến sĩ vẫn hành quân đúng giờ\" biểu thị quan hệ gì?", "lua_chon": ["Tương phản (nhượng bộ – tăng tiến/đối lập)", "Nguyên nhân – kết quả", "Điều kiện – kết quả", "Liệt kê"], "dap_an": 0, "giai": "Cặp quan hệ từ 'Tuy... nhưng...' biểu thị quan hệ tương phản."},
        {"hoi": "Kì 1 - Câu ghép \"Nếu trời tạnh ráo, chúng tôi sẽ đi dã ngoại\" biểu thị quan hệ gì?", "lua_chon": ["Điều kiện – kết quả", "Nguyên nhân – kết quả", "Tương phản", "Tăng tiến"], "dap_an": 0, "giai": "'Nếu... (thì)...' biểu thị quan hệ điều kiện – kết quả."},
        {"hoi": "Kì 1 - Câu ghép \"Vì trời mưa lớn nên đường bị ngập sâu\" biểu thị quan hệ gì?", "lua_chon": ["Nguyên nhân – kết quả", "Tương phản", "Điều kiện – kết quả", "Tăng tiến"], "dap_an": 0, "giai": "'Vì... nên...' nêu rõ nguyên nhân dẫn đến kết quả."},
        {"hoi": "Kì 1 - Trong câu văn, dấu phẩy có tác dụng gì khi đứng sau trạng ngữ?", "lua_chon": ["Tách trạng ngữ với các thành phần chính của câu", "Kết thúc câu văn", "Đánh dấu lời thoại", "Thay thế dấu ngoặc kép"], "dap_an": 0, "giai": "Dấu phẩy ngăn cách trạng ngữ giúp câu rõ ràng, dễ đọc và ngắt nhịp hợp lí."},
        {"hoi": "Kì 1 - Khi viết đoạn văn nghị luận, phần mở đoạn cần làm được điều gì?", "lua_chon": ["Trình bày toàn bộ dẫn chứng chi tiết", "Giới thiệu vấn đề nghị luận một cách tự nhiên, rõ ràng", "Kể lại một câu chuyện dài", "Liệt kê tài liệu tham khảo"], "dap_an": 1, "giai": "Mở đoạn nêu đúng vấn đề cần bàn luận và tạo sự dẫn dắt cho toàn đoạn."},
        {"hoi": "Kì 1 - Phần kết đoạn của đoạn văn nghị luận xã hội thường có nhiệm vụ gì?", "lua_chon": ["Mở ra một vấn đề hoàn toàn khác", "Khẳng định lại vấn đề, rút ra bài học nhận thức và hành động cho bản thân", "Chép lại nguyên văn mở đoạn", "Đặt câu hỏi bỏ ngỏ không giải đáp"], "dap_an": 1, "giai": "Kết đoạn chốt lại vấn đề và gửi gắm định hướng hành động, thông điệp tích cực."},
        {"hoi": "Kì 1 - Trong văn bản thông tin, nhan đề có vai trò gì quan trọng?", "lua_chon": ["Chỉ để chiếm chỗ ở đầu trang", "Khái quát nội dung chính và thu hút sự chú ý của người đọc", "Thay thế phần kết luận", "Là lời đối thoại giữa nhân vật"], "dap_an": 1, "giai": "Nhan đề tốt giúp người đọc nắm nhanh chủ đề và tạo hứng thú đọc văn bản."},
        {"hoi": "Kì 1 - Sa pô (đoạn giới thiệu ngắn dưới nhan đề báo chí/văn bản thông tin) có tác dụng gì?", "lua_chon": ["Tóm tắt thông tin cốt lõi, nêu bật ý chính để dẫn dắt vào bài", "Giải thích từ ngữ cuối bài", "Thay thế bảng số liệu", "Là phần kết thúc văn bản"], "dap_an": 0, "giai": "Sa pô nêu tóm lược trọng tâm và kích thích người đọc tiếp tục theo dõi."},
        {"hoi": "Kì 1 - Khi phân tích biện pháp tu từ trong một câu thơ/câu văn, trình tự nào đầy đủ và hiệu quả?", "lua_chon": ["Chỉ gọi tên biện pháp", "Chỉ ra từ ngữ/hình ảnh tạo biện pháp → gọi tên biện pháp → phân tích tác dụng gợi hình, gợi cảm và nhấn mạnh ý", "Đếm số chữ trong câu", "Viết cảm nghĩ chung chung không dẫn từ ngữ"], "dap_an": 1, "giai": "Đủ 3 bước: chỉ rõ biểu hiện – gọi tên – phân tích tác dụng nội dung và nghệ thuật."},
        {"hoi": "Kì 1 - Điểm giống nhau giữa ẩn dụ và hoán dụ là gì?", "lua_chon": ["Đều là phương thức chuyển nghĩa dựa trên sự liên tưởng và đều làm tăng sức gợi hình, gợi cảm", "Đều dựa trên sự tương đồng về hình dáng", "Đều dùng từ 'như' hoặc 'tựa'", "Đều là từ đồng âm"], "dap_an": 0, "giai": "Cả hai đều chuyển nghĩa qua liên tưởng và tăng giá trị biểu đạt; khác ở cơ sở liên tưởng (tương đồng vs gần gũi)."},
        {"hoi": "Kì 1 - Điểm khác nhau cơ bản giữa ẩn dụ và hoán dụ là gì?", "lua_chon": ["Ẩn dụ dựa trên nét tương đồng; hoán dụ dựa trên mối quan hệ gần gũi (bộ phận – toàn thể, vật chứa – vật bị chứa...)", "Ẩn dụ luôn có từ so sánh; hoán dụ không có", "Hoán dụ chỉ dùng trong thơ; ẩn dụ chỉ dùng trong văn xuôi", "Không có điểm khác nhau"], "dap_an": 0, "giai": "Phân biệt rõ ẩn dụ (tương đồng) và hoán dụ (gần gũi) giúp giải bài tập tiếng Việt chính xác."},
        {"hoi": "Kì 1 - Trong câu: \"Cả lớp vỗ tay rào rào chúc mừng bạn Minh\", từ \"Cả lớp\" là hình ảnh:", "lua_chon": ["Hoán dụ (chỉ toàn thể học sinh trong lớp)", "Ẩn dụ", "So sánh", "Nói quá"], "dap_an": 0, "giai": "'Cả lớp' chỉ tập thể học sinh đang có mặt trong lớp học."},
        {"hoi": "Kì 1 - Liệt kê tăng tiến khác liệt kê không tăng tiến ở điểm nào?", "lua_chon": ["Các vế/yếu tố được sắp xếp theo mức độ tăng dần hoặc giảm dần về ý nghĩa, quy mô, sắc thái", "Không dùng dấu phẩy", "Chỉ dùng hai từ", "Chỉ dùng trong văn bản khoa học"], "dap_an": 0, "giai": "Liệt kê tăng tiến có sự sắp xếp theo thang bậc mức độ/sắc thái."},
        {"hoi": "Kì 1 - Trong câu: \"Sức mạnh của đoàn kết có thể vượt qua mọi khó khăn, thử thách, gian nan\", cách sắp xếp từ ngữ tạo hiệu quả gì?", "lua_chon": ["Nhấn mạnh sắc thái và mức độ thử thách", "Làm câu văn rời rạc", "Giảm ý nghĩa câu", "Thay đổi chủ ngữ"], "dap_an": 0, "giai": "Liệt kê giúp nhấn mạnh tính chất thử thách và sức mạnh vượt qua."},
        {"hoi": "Kì 1 - Khi trình bày ý kiến phản biện trong thảo luận hoặc nghị luận, thái độ nào cần được giữ vững?", "lua_chon": ["Tôn trọng, khách quan, lập luận dựa trên lí lẽ và bằng chứng", "Công kích cá nhân người có ý kiến khác", "Gạt bỏ mọi ý kiến trái chiều mà không giải thích", "Nói lan man lạc đề"], "dap_an": 0, "giai": "Phản biện xây dựng luôn tôn trọng đối thoại và dựa trên lí lẽ, dẫn chứng xác đáng."},
        {"hoi": "Kì 1 - Yếu tố nào giúp đoạn văn nghị luận đảm bảo tính mạch lạc?", "lua_chon": ["Các câu cùng hướng về chủ đề và sắp xếp theo trình tự hợp lí", "Mỗi câu nói một chuyện khác nhau", "Dùng thật nhiều từ khó", "Không có dấu câu"], "dap_an": 0, "giai": "Mạch lạc thể hiện ở sự thống nhất chủ đề và trình tự sắp xếp ý rõ ràng, logic."},
        {"hoi": "Kì 1 - Yếu tố nào giúp đoạn văn nghị luận đảm bảo tính liên kết?", "lua_chon": ["Sử dụng hợp lí các phép liên kết (lặp, thế, nối, liên tưởng) giữa câu với câu, đoạn với đoạn", "Viết thật dài trên 500 chữ", "Lặp lại một câu ở đầu và cuối", "Tránh dùng từ nối"], "dap_an": 0, "giai": "Liên kết giúp các câu, đoạn nối kết chặt chẽ về mặt ngôn ngữ và ý nghĩa."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có yếu tố miêu tả kết hợp biểu cảm, người đọc cần chú ý:", "lua_chon": ["Cảnh vật/sự việc được miêu tả như thế nào và bộc lộ tình cảm gì của người viết", "Chỉ đếm số tính từ", "Bỏ qua phần cảm xúc", "Tóm tắt thành một từ"], "dap_an": 0, "giai": "Miêu tả làm nền cho cảm xúc; nhận ra sự hòa quyện ấy giúp hiểu sâu tâm hồn người viết."},
        {"hoi": "Kì 1 - Từ ngữ địa phương trong tác phẩm văn học thường có tác dụng gì?", "lua_chon": ["Gợi không gian vùng miền, tính cách nhân vật hoặc sắc thái văn hóa đặc trưng", "Luôn làm người đọc không hiểu gì", "Thay thế toàn bộ tiếng Việt phổ thông", "Là lỗi chính tả"], "dap_an": 0, "giai": "Từ địa phương đúng chỗ giúp tác phẩm đậm màu sắc vùng miền và chân thực hơn."},
        {"hoi": "Kì 1 - Biệt ngữ xã hội thường xuất hiện ở đối tượng hoặc nhóm nào?", "lua_chon": ["Một tầng lớp, nhóm tuổi, nghề nghiệp hoặc cộng đồng nhất định", "Tất cả mọi người trong mọi hoàn cảnh", "Chỉ trong từ điển cổ", "Chỉ trong văn bản pháp luật"], "dap_an": 0, "giai": "Biệt ngữ xã hội gắn với đặc trưng giao tiếp của một nhóm người hoặc lĩnh vực cụ thể."},
        {"hoi": "Kì 1 - Khi gặp từ ngữ chuyên ngành hoặc thuật ngữ trong văn bản đọc hiểu, ta nên:", "lua_chon": ["Dựa vào ngữ cảnh, giải thích từ hoặc tra cứu để hiểu đúng khái niệm gắn với lĩnh vực đó", "Đoán đại theo cảm tính", "Bỏ qua toàn bộ câu chứa từ đó", "Thay bằng từ tiếng Anh ngẫu nhiên"], "dap_an": 0, "giai": "Hiểu đúng thuật ngữ giúp nắm chính xác nội dung chuyên môn của văn bản."},
        {"hoi": "Kì 1 - Trong thơ trữ tình, \"nhân vật trữ tình\" là ai?", "lua_chon": ["Người trực tiếp bộc lộ cảm xúc, suy nghĩ và tâm trạng trong bài thơ", "Nhân vật phản diện trong truyện dài", "Người in sách", "Nhân vật chỉ xuất hiện ở lời tựa"], "dap_an": 0, "giai": "Nhân vật trữ tình là chủ thể cảm xúc, suy tư xuyên suốt bài thơ (không đồng nhất hoàn toàn với tác giả)."},
        {"hoi": "Kì 1 - Khi phân tích một khổ thơ, việc gắn hình ảnh thơ với hoàn cảnh sáng tác giúp gì?", "lua_chon": ["Hiểu sâu hơn bối cảnh lịch sử, tâm thế và chiều sâu ý nghĩa của câu thơ", "Làm sai lệch nội dung bài thơ", "Không cần đọc câu thơ nữa", "Chỉ để nhớ năm sinh tác giả"], "dap_an": 0, "giai": "Bối cảnh sáng tác giúp làm sáng tỏ tầng ý nghĩa gắn với thời đại và tâm trạng nhà thơ."},
        {"hoi": "Kì 1 - Trong bài nghị luận xã hội về \"lòng biết ơn\", dẫn chứng nào phù hợp và giàu sức thuyết phục?", "lua_chon": ["Trân trọng công lao cha mẹ, thầy cô, thế hệ đi trước và thể hiện bằng những việc làm thiết thực hằng ngày", "Chỉ nói suông không có hành động", "So sánh hơn thua vật chất", "Kể chuyện cười không liên quan"], "dap_an": 0, "giai": "Lòng biết ơn gắn với sự trân trọng và hành động đền đáp thiết thực trong đời sống."},
        {"hoi": "Kì 1 - Trong bài nghị luận xã hội về \"tinh thần tự học\", ý nào là luận điểm cốt lõi?", "lua_chon": ["Tự học giúp chủ động chiếm lĩnh tri thức, rèn tính kiên trì và thích ứng với sự thay đổi", "Tự học nghĩa là không cần thầy cô và bạn bè", "Chỉ học khi sắp kiểm tra", "Học vẹt cho qua chuyện"], "dap_an": 0, "giai": "Tự học là quá trình chủ động, bền bỉ tiếp thu và vận dụng kiến thức."},
        {"hoi": "Kì 1 - Lỗi dùng từ phổ biến khi làm bài viết là gì?", "lua_chon": ["Dùng từ không đúng nghĩa, sai sắc thái biểu cảm hoặc lặp từ không cần thiết", "Dùng từ đúng ngữ cảnh", "Có sử dụng từ ghép", "Có dùng dấu câu hợp lí"], "dap_an": 0, "giai": "Dùng sai nghĩa, sai sắc thái hoặc lặp từ vụng về làm câu văn thiếu chính xác, thiếu tự nhiên."},
        {"hoi": "Kì 1 - Lỗi ngữ pháp thường gặp trong bài viết của học sinh là:", "lua_chon": ["Câu thiếu chủ ngữ hoặc vị ngữ, sắp xếp sai trật tự từ, dùng sai quan hệ từ", "Câu đầy đủ thành phần nòng cốt", "Câu có trạng ngữ chỉ thời gian", "Câu có giải thích rõ ràng"], "dap_an": 0, "giai": "Thiếu thành phần chính hoặc nối sai quan hệ từ khiến câu mơ hồ, khó hiểu."},
        {"hoi": "Kì 1 - Khi soát lỗi bài viết trước khi nộp, bước nào nên làm?", "lua_chon": ["Đọc lại toàn bộ bài để kiểm tra chính tả, dùng từ, ngữ pháp, dấu câu và mức độ bám đề", "Gấp vở nộp ngay không xem lại", "Xóa hết phần kết bài", "Viết thêm ý lạc đề"], "dap_an": 0, "giai": "Rà soát kĩ giúp phát hiện và sửa kịp thời các lỗi diễn đạt, chính tả và bám sát yêu cầu đề."},
        {"hoi": "Kì 1 - Trong truyện kể, điểm nhìn trần thuật có thể dịch chuyển như thế nào?", "lua_chon": ["Từ người kể chuyện sang nhân vật, từ bên ngoài sang bên trong tâm lí nhân vật", "Không bao giờ thay đổi", "Chỉ nằm ở dấu chấm câu", "Chỉ xuất hiện ở tên truyện"], "dap_an": 0, "giai": "Dịch chuyển điểm nhìn giúp câu chuyện đa chiều, sinh động và giàu chiều sâu tâm lí."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có yếu tố trữ tình trong văn xuôi, ta cảm nhận được:", "lua_chon": ["Chất thơ, sự rung động tinh tế và vẻ đẹp cảm xúc ẩn sau sự việc, cảnh vật", "Sự khô khan, liệt kê máy móc", "Chỉ có số liệu thống kê", "Không có hình ảnh"], "dap_an": 0, "giai": "Chất trữ tình tạo nên sự mềm mại, sâu lắng và giàu cảm xúc cho văn xuôi."},
        {"hoi": "Kì 1 - Trong một đoạn văn nghị luận, nếu đưa quá nhiều dẫn chứng mà thiếu phân tích, lập luận sẽ ra sao?", "lua_chon": ["Dẫn chứng bị rời rạc, khó làm nổi bật luận điểm", "Luận điểm tự sáng tỏ mà không cần lí lẽ", "Bài viết ngắn hơn", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Dẫn chứng cần được phân tích gắn với luận điểm để chứng minh rõ ràng thay vì liệt kê thô."},
        {"hoi": "Kì 1 - Ngược lại, nếu chỉ có lí lẽ chung chung mà thiếu dẫn chứng cụ thể, đoạn văn sẽ:", "lua_chon": ["Khô khan, thiếu tính thực tiễn và sức thuyết phục", "Rất sinh động và hấp dẫn", "Đầy đủ mọi yêu cầu", "Tăng tính khách quan"], "dap_an": 0, "giai": "Lí lẽ kết hợp dẫn chứng tiêu biểu mới tạo nên sức nặng lập luận."},
        {"hoi": "Kì 1 - Khi viết bài phân tích một tác phẩm văn học, cách mở bài trực tiếp là:", "lua_chon": ["Đi thẳng vào giới thiệu tác giả, tác phẩm và vấn đề cần nghị luận", "Kể một câu chuyện dài 10 câu không liên quan", "Đặt câu hỏi vô nghĩa", "Đưa phần kết luận lên đầu"], "dap_an": 0, "giai": "Mở bài trực tiếp ngắn gọn, rõ ràng, nêu trúng vấn đề trọng tâm ngay từ đầu."},
        {"hoi": "Kì 1 - Cách mở bài gián tiếp có ưu điểm gì?", "lua_chon": ["Tạo sự lôi cuốn, gợi mở tự nhiên từ một ý tưởng, câu danh ngôn hoặc trải nghiệm liên quan trước khi dẫn vào vấn đề", "Không cần nêu tên tác phẩm hoặc vấn đề", "Luôn dài hơn thân bài", "Khó hiểu với người đọc"], "dap_an": 0, "giai": "Mở bài gián tiếp khéo léo dẫn dắt vào chủ đề nhưng vẫn phải đảm bảo rõ ràng, không lan man."},
        {"hoi": "Kì 1 - Trong văn bản thông tin giới thiệu một di tích, danh thắng hoặc hiện tượng tự nhiên, yếu tố nào thường xuất hiện?", "lua_chon": ["Vị trí, đặc điểm nổi bật, giá trị lịch sử – văn hóa – khoa học và thông tin minh họa", "Cốt truyện hư cấu có yếu tố phép thuật", "Lời thoại nhân vật tưởng tượng", "Khổ thơ lục bát"], "dap_an": 0, "giai": "Văn bản thông tin giới thiệu đối tượng thường cung cấp đặc điểm, giá trị và thông tin xác thực."},
        {"hoi": "Kì 1 - Khi đọc văn bản nghị luận, việc xác định \"luận điểm\" giúp ta:", "lua_chon": ["Nắm được hệ thống ý chính, tư tưởng chủ đạo mà người viết muốn khẳng định", "Biết được số trang của sách", "Đếm số dấu phẩy", "Đổi nội dung văn bản"], "dap_an": 0, "giai": "Luận điểm là xương sống của văn bản nghị luận, giúp người đọc nắm bắt mạch tư duy."},
        {"hoi": "Kì 1 - Trong câu: \"Dường như tiếng suối reo đang hòa cùng tiếng hát của núi rừng\", từ \"Dường như\" cho biết:", "lua_chon": ["Ấn tượng, cảm nhận mang tính phỏng đoán, rung cảm của người nghe", "Sự khẳng định tuyệt đối bằng số liệu", "Lời gọi người khác", "Dấu hiệu kết thúc đoạn"], "dap_an": 0, "giai": "'Dường như' diễn tả cảm nhận tinh tế, chưa khẳng định tuyệt đối."},
        {"hoi": "Kì 1 - Khi viết văn bản nghị luận, việc sử dụng từ ngữ chuyển ý ở đầu đoạn/câu có tác dụng gì?", "lua_chon": ["Giúp mạch lập luận trôi chảy, rõ ràng các bước triển khai ý", "Làm đứt gãy mạch văn", "Tăng số lượng từ thừa", "Thay thế dẫn chứng"], "dap_an": 0, "giai": "Từ ngữ chuyển ý giúp người đọc theo dõi dễ dàng sự phát triển của luận điểm."},
        {"hoi": "Kì 1 - Trong đọc hiểu văn bản truyện, khi nhân vật rơi vào hoàn cảnh khó khăn, việc phân tích hành động của nhân vật giúp:", "lua_chon": ["Hiểu rõ bản lĩnh, tính cách và thông điệp sống của tác giả", "Bỏ qua diễn biến cốt truyện", "Thay đổi kết thúc truyện", "Chỉ chú ý ngoại hình"], "dap_an": 0, "giai": "Hành động trong thử thách thường bộc lộ rõ nhất phẩm chất và giá trị sống của nhân vật."},
        {"hoi": "Kì 1 - Trong tiếng Việt, khi nào cần sử dụng dấu hai chấm?", "lua_chon": ["Trước lời dẫn trực tiếp, lời giải thích/liệt kê làm rõ ý cho phần trước", "Giữa chủ ngữ và vị ngữ ngắn", "Sau mỗi danh từ", "Thay cho dấu phẩy thông thường"], "dap_an": 0, "giai": "Dấu hai chấm báo hiệu phần giải thích, liệt kê hoặc lời dẫn trực tiếp."},
        {"hoi": "Kì 1 - Trong văn bản nghị luận xã hội về \"tinh thần trách nhiệm\", biểu hiện nào cho thấy một người có trách nhiệm?", "lua_chon": ["Dám nhận phần việc của mình, làm đến cùng và chịu trách nhiệm về kết quả, không đổ lỗi", "Né tránh khi gặp sự cố", "Đùn đẩy việc khó cho người khác", "Làm qua loa cho xong"], "dap_an": 0, "giai": "Tinh thần trách nhiệm thể hiện qua sự chủ động, cam kết và dám chịu trách nhiệm với hành động của mình."},
        {"hoi": "Kì 1 - Trong văn bản văn học, nhan đề đôi khi mang nghĩa hàm ẩn. Cách hiểu nhan đề chính xác là:", "lua_chon": ["Kết hợp cả nghĩa bề mặt và tầng nghĩa sâu xa gắn với chủ đề, hình tượng trung tâm của tác phẩm", "Chỉ dịch nghĩa từng từ tách rời", "Bỏ qua nhan đề khi đọc", "Suy diễn hoàn toàn không căn cứ"], "dap_an": 0, "giai": "Nhan đề thường cô đọng chủ đề hoặc hình tượng cốt lõi của tác phẩm."},
        {"hoi": "Kì 1 - Khi đọc một đoạn thơ có nhiều hình ảnh tương phản (sáng – tối, lạnh – ấm, chia xa – sum họp), tác dụng thường thấy là:", "lua_chon": ["Làm nổi bật sự đối lập về hoàn cảnh hoặc tâm trạng, tăng sức gợi cảm", "Làm mờ nhạt ý thơ", "Khiến câu thơ thiếu vần", "Không mang ý nghĩa gì"], "dap_an": 0, "giai": "Tương phản làm bật lên sự chênh lệch, khắc khoải hoặc niềm khát khao mãnh liệt."},
        {"hoi": "Kì 1 - Trong bài viết nghị luận văn học, để tránh kể lại cốt truyện quá dài, ta cần:", "lua_chon": ["Chỉ nhắc ngắn gọn sự kiện/chi tiết phục vụ trực tiếp cho việc làm sáng tỏ luận điểm", "Kể lại từ đầu đến cuối mọi chi tiết nhỏ", "Bỏ hết dẫn chứng từ văn bản", "Viết thành một truyện ngắn khác"], "dap_an": 0, "giai": "Phân tích văn học lấy sự kiện/chi tiết làm căn cứ lập luận chứ không biến thành bài tóm tắt truyện."},
        {"hoi": "Kì 1 - Khi trả lời câu hỏi đọc hiểu \"Nêu tác dụng của biện pháp tu từ...\", lỗi cần tránh là:", "lua_chon": ["Chỉ nêu tác dụng chung chung mà không gắn với hình ảnh, từ ngữ và nội dung cụ thể của câu thơ/câu văn", "Có chỉ ra từ ngữ tạo biện pháp", "Có phân tích gợi hình, gợi cảm", "Có liên hệ với ý nghĩa đoạn"], "dap_an": 0, "giai": "Cần gắn chặt tác dụng với ngữ cảnh cụ thể của câu/đoạn để bài làm sâu và đạt điểm cao."},
        {"hoi": "Kì 1 - Trong giao tiếp hằng ngày, việc lựa chọn ngữ điệu và thái độ phù hợp giúp:", "lua_chon": ["Truyền đạt thông điệp rõ ràng, tôn trọng người nghe và tránh hiểu lầm", "Khiến người nghe khó chịu", "Làm mất trọng tâm câu nói", "Không có tác dụng gì"], "dap_an": 0, "giai": "Ngữ điệu và thái độ phù hợp quyết định sự hiệu quả và văn hóa trong giao tiếp."},
        {"hoi": "Kì 1 - Trong một đoạn văn nghị luận, \"lí lẽ\" là gì?", "lua_chon": ["Những lập luận, giải thích, sự phân tích logic để làm rõ và bảo vệ luận điểm", "Chỉ là các con số ngẫu nhiên", "Lời kể chuyện đời thường", "Tên tác giả"], "dap_an": 0, "giai": "Lí lẽ là sự suy luận, giải thích chặt chẽ nhằm thuyết phục người đọc tin vào luận điểm."},
        {"hoi": "Kì 1 - Khi đọc một văn bản có sự kết hợp giữa tự sự, miêu tả và biểu cảm, yếu tố tự sự thường giữ vai trò:", "lua_chon": ["Dẫn dắt chuỗi sự việc, hành động để câu chuyện có diễn biến và cốt truyện", "Chỉ nêu cảm xúc thuần túy", "Thay thế phần phân tích", "Không cần thiết"], "dap_an": 0, "giai": "Tự sự tạo khung sự kiện, giúp miêu tả và biểu cảm có điểm tựa cụ thể."},
        {"hoi": "Kì 2 - Phương trình bậc hai một ẩn có dạng tổng quát là:", "lua_chon": ["ax + b = 0 (a ≠ 0)", "ax² + bx + c = 0 (a ≠ 0)", "ax³ + bx² + cx + d = 0", "a/x + b = 0"], "dap_an": 1, "giai": "Phương trình bậc hai một ẩn có dạng ax² + bx + c = 0 với a, b, c là các số thực và a ≠ 0."},
        {"hoi": "Kì 2 - Công thức biệt thức Delta (Δ) của phương trình ax² + bx + c = 0 (a ≠ 0) là:", "lua_chon": ["Δ = b² - 4ac", "Δ = b² + 4ac", "Δ = 2b - 4ac", "Δ = b - 4ac"], "dap_an": 0, "giai": "Biệt thức Delta tính theo công thức Δ = b² - 4ac."},
        {"hoi": "Kì 2 - Khi Δ > 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0) có:", "lua_chon": ["Vô nghiệm", "Hai nghiệm phân biệt", "Một nghiệm kép", "Vô số nghiệm"], "dap_an": 1, "giai": "Với Δ > 0, phương trình có hai nghiệm phân biệt."},
        {"hoi": "Kì 2 - Khi Δ = 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0) có:", "lua_chon": ["Hai nghiệm phân biệt", "Nghiệm kép x₁ = x₂ = -b/(2a)", "Vô nghiệm", "Ba nghiệm"], "dap_an": 1, "giai": "Với Δ = 0, phương trình có nghiệm kép x₁ = x₂ = -b/(2a)."},
        {"hoi": "Kì 2 - Khi Δ < 0, phương trình bậc hai ax² + bx + c = 0 (a ≠ 0):", "lua_chon": ["Vô nghiệm", "Có hai nghiệm phân biệt", "Có nghiệm kép", "Luôn có nghiệm nguyên"], "dap_an": 0, "giai": "Với Δ < 0, phương trình bậc hai vô nghiệm (trên tập số thực)."},
        {"hoi": "Kì 2 - Theo định lí Viète, nếu x₁, x₂ là hai nghiệm của phương trình ax² + bx + c = 0 (a ≠ 0) thì:", "lua_chon": ["x₁ + x₂ = -b/a và x₁·x₂ = c/a", "x₁ + x₂ = b/a và x₁·x₂ = -c/a", "x₁ + x₂ = c/a và x₁·x₂ = b/a", "x₁ + x₂ = -c/a và x₁·x₂ = b/a"], "dap_an": 0, "giai": "Hệ thức Viète: tổng hai nghiệm bằng -b/a, tích hai nghiệm bằng c/a."},
        {"hoi": "Kì 2 - Góc nội tiếp chắn nửa đường tròn có số đo bằng:", "lua_chon": ["45°", "60°", "90°", "180°"], "dap_an": 2, "giai": "Góc nội tiếp chắn nửa đường tròn là góc vuông, có số đo 90°."},
        {"hoi": "Kì 2 - Số đo của góc nội tiếp bằng:", "lua_chon": ["Bằng số đo cung bị chắn", "Một nửa số đo cung bị chắn", "Gấp đôi số đo cung bị chắn", "180° trừ số đo cung bị chắn"], "dap_an": 1, "giai": "Trong một đường tròn, số đo góc nội tiếp bằng nửa số đo cung bị chắn."},
        {"hoi": "Kì 2 - Góc ở tâm và góc nội tiếp cùng chắn một cung thì:", "lua_chon": ["Bằng nhau", "Góc ở tâm gấp đôi góc nội tiếp", "Góc nội tiếp gấp đôi góc ở tâm", "Phụ nhau"], "dap_an": 1, "giai": "Góc ở tâm có số đo bằng cung bị chắn, còn góc nội tiếp bằng nửa cung đó nên góc ở tâm gấp đôi."},
        {"hoi": "Kì 2 - Dấu hiệu nhận biết tứ giác nội tiếp đường tròn thường dùng là:", "lua_chon": ["Tứ giác có tổng hai góc đối bằng 180°", "Tứ giác có bốn cạnh bằng nhau", "Tứ giác có hai đường chéo vuông góc", "Tứ giác có hai cạnh song song"], "dap_an": 0, "giai": "Tứ giác có tổng hai góc đối bằng 180° (hoặc hai đỉnh kề cùng nhìn một cạnh dưới góc bằng nhau) nội tiếp được đường tròn."},
        {"hoi": "Kì 2 - Độ dài cung tròn bán kính R, góc ở tâm n° được tính theo công thức:", "lua_chon": ["l = (π·R·n) / 180", "l = 2·π·R·n", "l = π·R²·n / 360", "l = (π·R·n) / 90"], "dap_an": 0, "giai": "Độ dài cung tròn l = (πRn)/180 (hoặc 2πRn/360)."},
        {"hoi": "Kì 2 - Diện tích hình quạt tròn bán kính R, cung n° là:", "lua_chon": ["S = (π·R²·n) / 360", "S = 2·π·R·n", "S = (π·R·n) / 180", "S = π·R²"], "dap_an": 0, "giai": "Diện tích hình quạt tròn bằng (πR²n)/360 hoặc (l·R)/2."},
        {"hoi": "Kì 2 - Diện tích xung quanh của hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["Sxq = 2·π·r·h", "Sxq = π·r²·h", "Sxq = (1/3)·π·r²·h", "Sxq = 4·π·r²"], "dap_an": 0, "giai": "Diện tích xung quanh hình trụ bằng chu vi đáy nhân chiều cao: Sxq = 2πrh."},
        {"hoi": "Kì 2 - Thể tích của hình trụ có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = π·r²·h", "V = (1/3)·π·r²·h", "V = 2·π·r·h", "V = (4/3)·π·r³"], "dap_an": 0, "giai": "Thể tích hình trụ bằng diện tích đáy nhân chiều cao: V = πr²h."},
        {"hoi": "Kì 2 - Thể tích của hình nón có bán kính đáy r và chiều cao h là:", "lua_chon": ["V = (1/3)·π·r²·h", "V = π·r²·h", "V = (4/3)·π·r³", "V = π·r·l"], "dap_an": 0, "giai": "Thể tích hình nón bằng 1/3 thể tích hình trụ cùng đáy và chiều cao: V = (1/3)πr²h."},
        {"hoi": "Kì 2 - Diện tích mặt cầu bán kính R được tính theo công thức:", "lua_chon": ["S = 4·π·R²", "S = (4/3)·π·R³", "S = 2·π·R", "S = π·R²"], "dap_an": 0, "giai": "Diện tích mặt cầu bán kính R là S = 4πR²."},
        {"hoi": "Kì 2 - Thể tích hình cầu bán kính R là:", "lua_chon": ["V = (4/3)·π·R³", "V = 4·π·R²", "V = (1/3)·π·R³", "V = 2·π·R³"], "dap_an": 0, "giai": "Thể tích hình cầu bán kính R là V = (4/3)πR³."},
        {"hoi": "Kì 2 - Hàm số y = ax² (a ≠ 0) có đồ thị là một parabol nhận trục nào làm trục đối xứng?", "lua_chon": ["Trục tung Oy", "Trục hoành Ox", "Đường thẳng y = x", "Không có trục đối xứng"], "dap_an": 0, "giai": "Parabol y = ax² (a ≠ 0) có đỉnh tại gốc tọa độ O(0;0) và nhận trục Oy làm trục đối xứng."},
        {"hoi": "Kì 2 - Với hàm số y = ax² (a ≠ 0), khi a > 0 thì hàm số:", "lua_chon": ["Nghịch biến khi x < 0 và đồng biến khi x > 0", "Đồng biến khi x < 0 và nghịch biến khi x > 0", "Luôn đồng biến trên R", "Luôn nghịch biến trên R"], "dap_an": 0, "giai": "Khi a > 0, đồ thị hướng lên trên, hàm số giảm khi x < 0 và tăng khi x > 0."},
        {"hoi": "Kì 2 - Với hàm số y = ax² (a ≠ 0), khi a < 0 thì điểm cao nhất của đồ thị là:", "lua_chon": ["Gốc tọa độ O(0; 0)", "Điểm có tung độ âm nhất", "Không có điểm cao nhất", "Điểm trên trục Ox có x = 1"], "dap_an": 0, "giai": "Khi a < 0, parabol úp xuống, đạt giá trị lớn nhất y = 0 tại O(0; 0)."},
        {"hoi": "Kì 2 - Trong một đường tròn, đường kính vuông góc với một dây thì:", "lua_chon": ["Đi qua trung điểm của dây ấy", "Chia đôi cung lớn nhưng không chia đôi cung nhỏ", "Bằng độ dài dây ấy", "Song song với dây ấy"], "dap_an": 0, "giai": "Đường kính vuông góc với dây đi qua trung điểm của dây (nếu dây không đi qua tâm)."},
        {"hoi": "Kì 2 - Tiếp tuyến của đường tròn có tính chất gì đối với bán kính đi qua tiếp điểm?", "lua_chon": ["Vuông góc với bán kính tại tiếp điểm", "Song song với bán kính", "Cắt bán kính tại góc 45°", "Trùng với bán kính"], "dap_an": 0, "giai": "Tiếp tuyến luôn vuông góc với bán kính tại tiếp điểm."},
        {"hoi": "Kì 2 - Nếu hai tiếp tuyến của một đường tròn cắt nhau tại một điểm thì:", "lua_chon": ["Khoảng cách từ điểm đó đến hai tiếp điểm bằng nhau", "Tia nối từ điểm đó đến tâm là tia phân giác của góc tạo bởi hai tiếp tuyến", "Tia nối từ tâm đến điểm đó là tia phân giác của góc tạo bởi hai bán kính qua tiếp điểm", "Cả ba ý trên đều đúng"], "dap_an": 3, "giai": "Tính chất hai tiếp tuyến cắt nhau bao gồm cả ba kết luận trên."},
        {"hoi": "Kì 2 - Khi giải bài toán thực tế bằng cách lập phương trình hoặc hệ phương trình, bước đầu tiên là:", "lua_chon": ["Chọn ẩn số và đặt điều kiện thích hợp cho ẩn", "Thay số ngẫu nhiên vào đáp án", "Vẽ hình tròn", "Bỏ qua đơn vị"], "dap_an": 0, "giai": "Cần xác định ẩn, đơn vị và điều kiện xác định của ẩn trước khi lập phương trình/hệ phương trình."},
        {"hoi": "Kì 2 - Sau khi tìm được nghiệm của phương trình/hệ phương trình trong bài toán thực tế, ta cần làm gì?", "lua_chon": ["Đối chiếu điều kiện của ẩn và trả lời sát với yêu cầu đề bài", "Nhận mọi giá trị tìm được", "Bỏ qua phần kết luận", "Đổi dấu nghiệm"], "dap_an": 0, "giai": "Phải kiểm tra nghiệm có thỏa mãn điều kiện thực tế (ví dụ số người/số sản phẩm nguyên dương) hay không."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10 môn Ngữ văn, khi phân tích một đoạn trích thơ hoặc truyện, luận điểm cần:", "lua_chon": ["Bám sát ngữ liệu được cho trong đề và triển khai rõ ràng, có chiều sâu", "Nói lan man sang tác phẩm khác không liên quan", "Chép lại nguyên văn ngữ liệu", "Chỉ nêu cảm nhận một dòng"], "dap_an": 0, "giai": "Luận điểm phải gắn chặt với đoạn trích/tác phẩm đề bài yêu cầu và có lí lẽ, dẫn chứng cụ thể."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội khoảng 200 chữ ở giai đoạn ôn thi vào 10, phân bổ thời gian và dung lượng hợp lí giúp:", "lua_chon": ["Đảm bảo đủ mở đoạn – triển khai luận điểm, lí lẽ, dẫn chứng – kết đoạn trong giới hạn độ dài", "Dồn toàn bộ thời gian cho mở đoạn", "Viết quá dài vượt xa yêu cầu", "Bỏ qua dẫn chứng"], "dap_an": 0, "giai": "Bố cục chặt chẽ và kiểm soát độ dài tốt giúp đoạn văn cô đọng, giàu sức thuyết phục."},
        {"hoi": "Kì 2 - Trong câu hỏi đọc hiểu yêu cầu \"Chỉ ra và nêu tác dụng của một phép tu từ\", nếu có hai cách hiểu hợp lí thì nên:", "lua_chon": ["Chọn cách rõ ràng, thuyết phục nhất và trình bày đầy đủ cả hai bước gọi tên – phân tích tác dụng", "Viết mâu thuẫn tự bác bỏ nhau", "Chỉ ghi một từ duy nhất", "Bỏ trống"], "dap_an": 0, "giai": "Trình bày rõ ràng, nhất quán và phân tích sát ngữ cảnh sẽ tối ưu điểm số."},
        {"hoi": "Kì 2 - Khi gặp câu hỏi đọc hiểu vận dụng liên hệ thực tiễn (ví dụ: \"Từ văn bản, em rút ra bài học gì cho bản thân?\"), cần tránh:", "lua_chon": ["Nói sáo rỗng, chung chung không gắn với nội dung văn bản và đời sống thực tế", "Nêu bài học cụ thể, chân thành", "Liên hệ hành động thiết thực", "Giữ giọng văn nghiêm túc, tích cực"], "dap_an": 0, "giai": "Bài học rút ra cần gắn với thông điệp văn bản và có ý nghĩa thực tế với học sinh."},
        {"hoi": "Kì 2 - Trong ôn tập tiếng Việt cuối năm, phân biệt rõ \"nghĩa gốc\" và \"nghĩa chuyển\" giúp:", "lua_chon": ["Giải nghĩa từ chính xác và nhận diện đúng các biện pháp ẩn dụ, hoán dụ từ vựng", "Tăng số lượng từ vựng thừa", "Không cần đọc ngữ cảnh", "Viết câu dài hơn"], "dap_an": 0, "giai": "Nắm chắc nghĩa gốc/nghĩa chuyển hỗ trợ tốt cả phần tiếng Việt lẫn đọc hiểu – nghị luận."},
        {"hoi": "Kì 2 - Khi chuyển lời dẫn trực tiếp sang lời dẫn gián tiếp có đại từ nhân xưng, ta cần chú ý:", "lua_chon": ["Điều chỉnh ngôi xưng cho phù hợp với người thuật lại và ngữ cảnh của câu", "Giữ nguyên ngôi 'tôi' trong mọi trường hợp", "Xóa luôn chủ ngữ", "Thêm dấu ngoặc kép"], "dap_an": 0, "giai": "Ngôi xưng cần được điều chỉnh linh hoạt để câu dẫn gián tiếp tự nhiên, đúng ngữ cảnh."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản nghị luận, để tóm tắt luận điểm của tác giả, ta cần:", "lua_chon": ["Tìm các ý khái quát, câu chủ đề và lập luận trọng tâm của từng đoạn/phần", "Liệt kê toàn bộ ví dụ phụ", "Thay đổi quan điểm của tác giả", "Chỉ chép câu đầu tiên của bài"], "dap_an": 0, "giai": "Tóm tắt luận điểm cần chắt lọc các ý lớn mang tính định hướng tư tưởng của văn bản."},
        {"hoi": "Kì 2 - Khi đọc văn bản thông tin có nhiều đề mục con, các đề mục con giúp gì cho người đọc?", "lua_chon": ["Phân chia hệ thống thông tin rõ ràng, dễ tìm kiếm và nắm bắt cấu trúc văn bản", "Làm rối bố cục", "Che giấu nội dung chính", "Thay thế phần kết luận"], "dap_an": 0, "giai": "Đề mục giúp tổ chức thông tin khoa học, trực quan và thuận tiện tra cứu."},
        {"hoi": "Kì 2 - Trong bài nghị luận xã hội, nếu dẫn chứng lấy từ đời sống hằng ngày, điều quan trọng nhất là gì?", "lua_chon": ["Dẫn chứng có thật hoặc mang tính phổ quát, sát với vấn đề và được phân tích đúng trọng tâm", "Kể chuyện dài dòng không liên quan", "Dùng từ ngữ thô tục", "Không giải thích ý nghĩa dẫn chứng"], "dap_an": 0, "giai": "Dẫn chứng đời sống gần gũi nhưng phải xác đáng và gắn với luận điểm mới tạo sức thuyết phục."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, nếu dùng quá nhiều câu cảm thán hoặc câu hỏi tu từ sẽ dễ gây ra điều gì?", "lua_chon": ["Làm bài viết thiên về cảm xúc bề mặt, giảm tính chặt chẽ và khách quan của lập luận", "Tăng tính khoa học cho bài viết", "Giúp lập luận rõ ràng hơn", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Nghị luận cần giữ sự cân bằng giữa lí lẽ, dẫn chứng và sắc thái biểu cảm vừa phải."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, câu chốt/câu kết đoạn nên hướng tới điều gì?", "lua_chon": ["Khẳng định lại vấn đề và gợi mở suy nghĩ, hành động tích cực, gọn gàng", "Mở thêm một luận điểm mới chưa bàn", "Đặt câu hỏi không rõ nghĩa", "Lặp lại nguyên văn hai câu trước"], "dap_an": 0, "giai": "Câu kết đoạn gọn, rõ và có sức đọng sẽ giúp đoạn văn hoàn chỉnh hơn."},
        {"hoi": "Kì 2 - Khi đọc hiểu một bài thơ trữ tình, việc xác định \"mạch cảm xúc\" giúp ta:", "lua_chon": ["Theo dõi sự vận động, phát triển tình cảm của nhân vật trữ tình từ đầu đến cuối bài", "Biết số chữ của mỗi dòng", "Tìm lỗi chính tả", "Đếm số dấu phẩy"], "dap_an": 0, "giai": "Mạch cảm xúc là sợi dây xuyên suốt giúp hiểu sự chuyển biến tâm trạng trong bài thơ."},
        {"hoi": "Kì 2 - Khi mạch cảm xúc trong bài thơ chuyển từ bâng khuâng, trầm lắng sang niềm tin, hi vọng, điều đó thể hiện:", "lua_chon": ["Sự vận động nội tâm tích cực, vươn lên trước hoàn cảnh hoặc thời gian", "Sự mâu thuẫn không có ý nghĩa", "Lỗi bố cục của bài thơ", "Sự lặp lại đơn điệu"], "dap_an": 0, "giai": "Sự chuyển biến cảm xúc thường phản ánh chiều sâu tâm hồn và tư tưởng của tác giả."},
        {"hoi": "Kì 2 - Trong truyện ngắn, chi tiết lặp lại nhiều lần hoặc mang tính biểu tượng thường có ý nghĩa gì?", "lua_chon": ["Gợi mở chủ đề, tâm trạng nhân vật hoặc bước ngoặt quan trọng của câu chuyện", "Chỉ để lấp đầy trang giấy", "Không liên quan đến cốt truyện", "Là lỗi đánh máy"], "dap_an": 0, "giai": "Chi tiết lặp lại hoặc mang tính biểu tượng thường giữ vai trò nhấn mạnh tư tưởng tác phẩm."},
        {"hoi": "Kì 2 - Khi so sánh hai nhân vật hoặc hai chi tiết trong cùng một tác phẩm hoặc hai văn bản, bước đầu tiên là:", "lua_chon": ["Xác định rõ tiêu chí so sánh (phẩm chất, hoàn cảnh, nghệ thuật, thông điệp...)", "Liệt kê ngẫu nhiên không có tiêu chí", "Chỉ nêu điểm khác nhau", "Bỏ qua nội dung văn bản"], "dap_an": 0, "giai": "Có tiêu chí rõ ràng giúp chỉ ra chính xác điểm tương đồng và khác biệt."},
        {"hoi": "Kì 2 - Sau khi chỉ ra điểm giống và khác nhau, phần có giá trị nhất của thao tác so sánh là gì?", "lua_chon": ["Lí giải nguyên nhân của sự giống/khác nhau và nêu ý nghĩa đối với việc làm sáng tỏ vấn đề", "Đếm số câu văn", "Chép lại nguyên văn", "Kết thúc đột ngột"], "dap_an": 0, "giai": "Lí giải ý nghĩa của sự so sánh giúp bài phân tích sâu sắc hơn chứ không dừng ở liệt kê."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, bảng thống kê hoặc biểu đồ giúp người đọc:", "lua_chon": ["Trực quan hóa dữ liệu, dễ so sánh và nhận diện nhanh quy luật/xu hướng", "Thay thế toàn bộ chữ viết", "Tạo yếu tố hư cấu", "Làm giảm tính chính xác"], "dap_an": 0, "giai": "Bảng biểu và biểu đồ hỗ trợ tiếp nhận thông tin định lượng nhanh và trực quan."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản thông tin về môi trường hoặc công nghệ, câu hỏi \"Tác giả có thái độ như thế nào đối với vấn đề...?\" yêu cầu ta:", "lua_chon": ["Nhận diện quan điểm, sự trân trọng, cảnh báo hay kêu gọi hành động thể hiện qua từ ngữ và lập luận", "Đoán theo sở thích cá nhân không dựa vào văn bản", "Chỉ chép tên tác giả", "Bỏ qua phần kết"], "dap_an": 0, "giai": "Thái độ của tác giả bộc lộ qua cách chọn từ, lập luận và thông điệp gửi gắm trong văn bản."},
        {"hoi": "Kì 2 - Trong viết đoạn văn nghị luận xã hội, cách mở đoạn bằng một câu nhận định/câu chủ đề rõ ràng phù hợp nhất khi:", "lua_chon": ["Cần đi thẳng vào trọng tâm và kiểm soát tốt độ dài khoảng 200 chữ", "Muốn viết thành bài văn dài 5 trang", "Không có luận điểm rõ ràng", "Muốn kể chuyện dài"], "dap_an": 0, "giai": "Mở đoạn bằng câu chủ đề giúp định hướng mạch viết chặt chẽ, tiết kiệm chữ."},
        {"hoi": "Kì 2 - Khi phân tích một hình ảnh thơ đẹp, ta cần làm rõ cả hai phương diện:", "lua_chon": ["Giá trị gợi hình (cảnh sắc, đường nét, màu sắc) và giá trị gợi cảm (tâm trạng, tình cảm, tư tưởng)", "Chỉ nói về số vần", "Chỉ chép lại câu thơ", "Bỏ qua cảm xúc người đọc"], "dap_an": 0, "giai": "Hình ảnh thơ đẹp luôn gắn kết chặt chẽ giữa bức tranh gợi hình và tầng cảm xúc gợi cảm."},
        {"hoi": "Kì 2 - Trong câu văn, dấu phẩy dùng để ngăn cách các vế của câu ghép khi:", "lua_chon": ["Các vế câu có quan hệ chặt chẽ và cần ngắt nhịp rõ ràng", "Câu chỉ có một cụm từ", "Muốn kết thúc đoạn văn", "Thay thế dấu chấm hết câu"], "dap_an": 0, "giai": "Dấu phẩy giúp phân tách các vế câu ghép hoặc các thành phần đồng chức rõ ràng."},
        {"hoi": "Kì 2 - Khi viết bài nghị luận về một vấn đề văn học, việc trích dẫn ngắn gọn câu thơ/câu văn tiêu biểu có tác dụng gì?", "lua_chon": ["Làm bằng chứng trực tiếp, tăng tính xác thực và sức thuyết phục cho lập luận", "Kéo dài số dòng vô ích", "Thay thế phần phân tích", "Làm người đọc khó theo dõi"], "dap_an": 0, "giai": "Dẫn chứng trích đúng và ngắn gọn giúp lập luận có căn cứ vững chắc từ văn bản."},
        {"hoi": "Kì 2 - Sau khi trích dẫn một câu thơ hoặc câu văn trong bài nghị luận văn học, ta cần:", "lua_chon": ["Phân tích từ ngữ, hình ảnh, biện pháp nghệ thuật và ý nghĩa của câu dẫn để làm rõ luận điểm", "Bỏ mặc câu dẫn không bình luận", "Trích liền 10 câu không phân tích", "Đổi nội dung câu dẫn"], "dap_an": 0, "giai": "Trích dẫn phải đi đôi với phân tích thì mới phát huy giá trị chứng minh."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận xã hội về \"tính trung thực\", biểu hiện nào trái với đức tính này?", "lua_chon": ["Gian lận trong học tập, giấu giếm khuyết điểm hoặc nói dối để trục lợi", "Thừa nhận sai sót và sửa chữa", "Nói đúng sự thật một cách chân thành", "Giữ lời hứa"], "dap_an": 0, "giai": "Trung thực là tôn trọng sự thật và ngay thẳng; gian lận, dối trá đi ngược lại phẩm chất này."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận xã hội về \"sự kiên trì\", nhận định nào đúng?", "lua_chon": ["Kiên trì giúp vượt qua trở ngại ban đầu để đạt mục tiêu dài hạn, khác với sự bảo thủ mù quáng", "Kiên trì là cố chấp làm sai dù đã biết rõ", "Chỉ cần kiên trì khi mọi việc thuận lợi", "Kiên trì không cần kế hoạch"], "dap_an": 0, "giai": "Kiên trì gắn với mục tiêu đúng đắn và nỗ lực bền bỉ, phân biệt với sự cố chấp mù quáng."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản có yếu tố tự sự kết hợp nghị luận, người đọc cần nhận ra:", "lua_chon": ["Câu chuyện/sự việc gợi ra suy ngẫm hay bài học tư tưởng nào mà người viết muốn nhấn mạnh", "Chỉ có hành động không có suy nghĩ", "Không có nhân vật nào cả", "Chỉ là bảng kê khai"], "dap_an": 0, "giai": "Sự kết hợp tự sự và nghị luận giúp câu chuyện vừa sinh động vừa giàu tính triết lí."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, thuật ngữ chuyên ngành thường được giải thích để:", "lua_chon": ["Giúp người đọc phổ thông hiểu chính xác khái niệm mà không bị vướng rào cản ngôn ngữ", "Làm văn bản dài hơn", "Thay đổi số liệu", "Tạo yếu tố gây cười"], "dap_an": 0, "giai": "Giải thích thuật ngữ giúp thông tin khoa học, chuyên môn trở nên dễ tiếp cận hơn."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, lỗi \"lặp ý\" xảy ra khi nào?", "lua_chon": ["Các câu trong đoạn diễn đạt lại cùng một nội dung bằng cách nói khác mà không phát triển thêm ý mới", "Mỗi câu triển khai một khía cạnh của luận điểm", "Có sử dụng dẫn chứng cụ thể", "Có câu kết đoạn"], "dap_an": 0, "giai": "Lặp ý làm đoạn văn dậm chân tại chỗ, thiếu sự phát triển chiều sâu lập luận."},
        {"hoi": "Kì 2 - Trong bài nghị luận xã hội, nếu đề cập đến giải pháp, giải pháp đó nên:", "lua_chon": ["Hướng tới cá nhân, gia đình, nhà trường hoặc cộng đồng tùy theo phạm vi vấn đề", "Chỉ nêu chung chung không có đối tượng thực hiện", "Mâu thuẫn với luận điểm", "Bỏ qua tính khả thi"], "dap_an": 0, "giai": "Xác định đúng chủ thể thực hiện giúp giải pháp cụ thể và sát thực tế hơn."},
        {"hoi": "Kì 2 - Khi đọc một đoạn thơ, nếu thấy câu thơ sử dụng nhiều động từ mạnh, tác dụng thường là:", "lua_chon": ["Tạo sự vận động, mạnh mẽ, dứt khoát hoặc khắc họa hành động, khí thế nổi bật", "Làm câu thơ tĩnh lặng hoàn toàn", "Không có tác dụng biểu đạt", "Làm mất nghĩa của câu"], "dap_an": 0, "giai": "Động từ mạnh giúp diễn tả rõ hành động, chuyển động hoặc khí thế của sự vật, con người."},
        {"hoi": "Kì 2 - Trong văn bản văn học, sự đối lập giữa khung cảnh thiên nhiên yên bình và tâm trạng xao xuyến của nhân vật thường tạo hiệu quả:", "lua_chon": ["Làm nổi bật chiều sâu tâm trạng nội tâm và tăng tính gợi cảm cho bức tranh", "Làm giảm giá trị thẩm mĩ", "Sai ngữ pháp", "Khiến câu chuyện thiếu mạch lạc"], "dap_an": 0, "giai": "Cảnh và tình tương phản hoặc hòa quyện đều góp phần khắc họa tâm trạng tinh tế."},
        {"hoi": "Kì 2 - Khi trả lời câu hỏi đọc hiểu \"Theo văn bản, vì sao...\", cách làm đúng là:", "lua_chon": ["Tìm trực tiếp hoặc suy luận hợp lí từ thông tin có trong văn bản, không tự bịa thêm ngoài văn bản", "Trả lời theo suy đoán không căn cứ", "Chép câu hỏi làm đáp án", "Bỏ qua từ khóa 'vì sao'"], "dap_an": 0, "giai": "Câu hỏi 'vì sao' bám vào văn bản yêu cầu chỉ ra nguyên nhân/lí do đúng với nội dung đã cho."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, việc luyện giải đề theo thời gian thực giúp ích gì?", "lua_chon": ["Rèn tâm lí bình tĩnh, phân bổ thời gian hợp lí giữa các phần và phát hiện lỗ hổng kiến thức", "Không cần học kiến thức nền", "Chỉ để xem điểm số ngẫu nhiên", "Thay thế việc đọc kĩ đề"], "dap_an": 0, "giai": "Luyện đề có bấm giờ giúp làm quen áp lực phòng thi và quản lí thời gian hiệu quả."},
        {"hoi": "Kì 2 - Khi làm bài thi vào 10, nguyên tắc quan trọng khi gặp câu hỏi khó là:", "lua_chon": ["Không sa đà quá lâu vào một câu, làm chắc các câu vừa sức trước rồi quay lại câu khó", "Bỏ trắng toàn bộ phần còn lại", "Làm bừa không suy nghĩ", "Nộp bài sớm khi chưa kiểm tra"], "dap_an": 0, "giai": "Phân bổ sức lực hợp lí giúp tối ưu điểm số ở những câu chắc chắn trước khi dồn sức cho câu phân hóa."},
        {"hoi": "Kì 2 - Trong viết đoạn văn nghị luận xã hội, nếu dùng câu danh ngôn làm ý dẫn, ta cần:", "lua_chon": ["Giải thích ngắn gọn ý nghĩa câu danh ngôn và gắn chặt với vấn đề đang bàn luận", "Chép câu danh ngôn rồi bỏ đó không liên hệ", "Dùng câu danh ngôn trái nghĩa với luận điểm", "Viết dài 10 dòng chỉ để giải thích danh ngôn"], "dap_an": 0, "giai": "Câu danh ngôn chỉ thực sự phát huy tác dụng khi được giải thích và nối đúng với luận điểm."},
        {"hoi": "Kì 2 - Khi phân tích nhân vật trong truyện ngắn, việc chú ý đến sự thay đổi của nhân vật ở cuối truyện giúp:", "lua_chon": ["Nhận ra sự trưởng thành, thức tỉnh hoặc thông điệp sâu sắc mà tác giả gửi gắm", "Bỏ qua diễn biến trước đó", "Đổi cốt truyện", "Không cần chú ý chi tiết"], "dap_an": 0, "giai": "Sự vận động của nhân vật thường chứa đựng ý nghĩa tư tưởng quan trọng của tác phẩm."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, tính khách quan thể hiện rõ nhất ở điểm nào?", "lua_chon": ["Trình bày thông tin dựa trên sự thật, số liệu, nguồn dẫn rõ ràng, hạn chế cảm xúc chủ quan áp đặt", "Dùng toàn từ ngữ cảm thán", "Bịa đặt thông tin cho hấp dẫn", "Chỉ nêu ý kiến cá nhân"], "dap_an": 0, "giai": "Khách quan là nền tảng của văn bản thông tin đáng tin cậy."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản nghị luận, nhận ra \"luận cứ\" giúp ta phân biệt được:", "lua_chon": ["Đâu là ý kiến chính (luận điểm), đâu là lí lẽ và dẫn chứng làm rõ cho ý kiến đó", "Số từ trong từng câu", "Tên phông chữ", "Số trang của tài liệu"], "dap_an": 0, "giai": "Phân biệt luận điểm với lí lẽ, dẫn chứng giúp đọc hiểu cấu trúc lập luận mạch lạc."},
        {"hoi": "Kì 2 - Trong câu: \"Thật vậy, đọc sách mở ra cho ta những chân trời mới\", cụm từ \"Thật vậy\" có tác dụng:", "lua_chon": ["Khẳng định, nối tiếp và củng cố tính xác đáng cho ý vừa nêu hoặc sắp nêu", "Phủ nhận toàn bộ câu trước", "Hỏi lại người đọc", "Ngắt câu vô nghĩa"], "dap_an": 0, "giai": "'Thật vậy' tạo sự đồng tình, khẳng định và nối mạch lập luận tự nhiên."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, viết sai chính tả tên riêng hoặc thuật ngữ quan trọng sẽ gây ra điều gì?", "lua_chon": ["Làm giảm sự chỉn chu, độ chính xác và ấn tượng tốt của bài làm", "Tăng điểm trình bày", "Không ảnh hưởng gì", "Giúp câu văn rõ nghĩa hơn"], "dap_an": 0, "giai": "Chính tả chuẩn xác thể hiện sự cẩn thận và giúp người chấm đọc trôi chảy."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản văn học, khi gặp một hình ảnh thiên nhiên gắn với tâm trạng con người, ta thường phân tích theo hướng:", "lua_chon": ["Thiên nhiên vừa là bức tranh thực tế vừa là tấm gương phản chiếu tâm trạng, nỗi niềm nhân vật", "Thiên nhiên chỉ là vật trang trí ngẫu nhiên", "Tách rời hoàn toàn khỏi con người", "Chỉ liệt kê tên cây cỏ"], "dap_an": 0, "giai": "Trong văn học, thiên nhiên thường cộng hưởng và soi chiếu đời sống nội tâm con người."},
        {"hoi": "Kì 2 - Khi viết bài phân tích một đoạn trích văn học, luận điểm phụ cần đảm bảo:", "lua_chon": ["Phục vụ trực tiếp cho luận điểm chính, không trùng lặp và sắp xếp có trật tự", "Mỗi luận điểm nói một chủ đề tách rời", "Không có dẫn chứng đi kèm", "Quá dài dòng lan man"], "dap_an": 0, "giai": "Hệ thống luận điểm phụ rõ ràng, không trùng lặp giúp bài viết có khung sườn vững chắc."},
        {"hoi": "Kì 2 - Trong nghị luận xã hội về \"ý thức bảo vệ môi trường\", hành động nào thể hiện trách nhiệm bền vững?", "lua_chon": ["Phân loại rác, hạn chế đồ nhựa dùng một lần, tiết kiệm điện nước và lan tỏa thói quen xanh trong cộng đồng", "Xả rác bừa bãi khi không có ai nhìn", "Làm theo phong trào một ngày rồi bỏ", "Đổ hết trách nhiệm cho người khác"], "dap_an": 0, "giai": "Bảo vệ môi trường hiệu quả cần xuất phát từ thói quen nhỏ hằng ngày và duy trì lâu dài."},
        {"hoi": "Kì 2 - Khi ôn tập toàn diện cho kì thi tuyển sinh vào lớp 10, cách học hiệu quả nhất là:", "lua_chon": ["Kết hợp nắm chắc kiến thức nền tảng, luyện kĩ năng đọc hiểu – viết đoạn/bài và rút kinh nghiệm sau từng đề làm", "Học tủ một vài dạng bài duy nhất", "Học dồn sát ngày thi mà không ôn lại lỗi sai", "Chỉ đọc lướt đáp án mà không tự làm"], "dap_an": 0, "giai": "Học có hệ thống, luyện kĩ năng thực hành và sửa lỗi sai đều đặn giúp tiến bộ vững chắc."},
        {"hoi": "Kì 2 - Khi đọc hiểu một văn bản bất kì trong đề thi, bước đầu tiên luôn là:", "lua_chon": ["Đọc kĩ toàn bộ văn bản và câu hỏi để xác định đúng yêu cầu, từ khóa và ngữ liệu liên quan", "Viết đáp án ngay khi chưa đọc hết câu hỏi", "Bỏ qua phần chú thích dưới chân trang", "Đổi nội dung câu hỏi"], "dap_an": 0, "giai": "Đọc kĩ văn bản và câu hỏi giúp tránh hiểu nhầm yêu cầu và xác định đúng trọng tâm trả lời."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, sự gắn kết giữa \"luận điểm – lí lẽ – dẫn chứng\" tạo nên điều gì?", "lua_chon": ["Một lập luận hoàn chỉnh, có định hướng, có giải thích và có bằng chứng thuyết phục", "Một đoạn văn thiếu cấu trúc", "Chỉ có cảm xúc cá nhân", "Sự liệt kê rời rạc"], "dap_an": 0, "giai": "Ba yếu tố này bổ trợ cho nhau để tạo nên sức thuyết phục của đoạn văn nghị luận."},
        {"hoi": "Kì 2 - Khi viết kết bài cho bài văn nghị luận, điều nên làm là:", "lua_chon": ["Khái quát lại vấn đề, khẳng định giá trị/ý nghĩa và gửi gắm thông điệp hoặc liên hệ gọn gàng", "Đưa ra một luận điểm hoàn toàn mới chưa phân tích", "Chép lại y nguyên mở bài", "Kết thúc cụt ngủn không có ý khái quát"], "dap_an": 0, "giai": "Kết bài gọn, chặt và có dư âm giúp bài văn khép lại trọn vẹn."},
        {"hoi": "Kì 2 - Trong giao tiếp và viết lách, sử dụng câu văn rõ ràng, mạch lạc, đúng ngữ pháp thể hiện:", "lua_chon": ["Tư duy logic và khả năng làm chủ ngôn ngữ của người viết", "Sự cứng nhắc không cần thiết", "Thiếu sáng tạo", "Khó tiếp cận người đọc"], "dap_an": 0, "giai": "Ngôn ngữ trong sáng, chuẩn mực là nền tảng để diễn đạt tư tưởng rõ ràng và thuyết phục."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, khi làm sai một câu trắc nghiệm hoặc tự luận, việc ghi chú lại lí do sai giúp:", "lua_chon": ["Nhận diện đúng điểm yếu (hổng kiến thức, đọc sót từ khóa hay tính nhầm) để không lặp lại ở đề sau", "Tăng số trang vở ghi chép", "Không cần làm lại câu đó", "Chỉ để xem lại cho vui"], "dap_an": 0, "giai": "Phân tích lỗi sai theo từng nguyên nhân giúp lấp đúng lỗ hổng kiến thức và kĩ năng làm bài."},
        {"hoi": "Kì 2 - Khi phân tích một đoạn văn tự sự hoặc trữ tình, việc chú ý tới giọng điệu của người kể/nhân vật giúp:", "lua_chon": ["Cảm nhận rõ sắc thái tình cảm (tha thiết, sâu lắng, trầm tư, hào sảng...) của văn bản", "Đếm số lượng từ đơn", "Bỏ qua mạch truyện", "Thay đổi chủ đề"], "dap_an": 0, "giai": "Giọng điệu phản ánh thái độ và tâm thế cảm xúc của người viết đối với sự việc, con người."},
        {"hoi": "Kì 2 - Trong văn bản thông tin, nếu số liệu thống kê được trích dẫn không rõ nguồn hoặc thiếu mốc thời gian, điều đó ảnh hưởng thế nào?", "lua_chon": ["Làm giảm độ tin cậy và tính chính xác của thông tin", "Làm thông tin thuyết phục hơn", "Không ảnh hưởng gì", "Tăng giá trị văn học"], "dap_an": 0, "giai": "Số liệu cần có nguồn và thời điểm rõ ràng để đảm bảo tính xác thực."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội, việc dùng từ ngữ khẳng định quá tuyệt đối khi chưa đủ cơ sở dễ dẫn đến:", "lua_chon": ["Lập luận phiến diện, dễ bị phản bác", "Bài viết sâu sắc hơn", "Tăng dẫn chứng thực tế", "Rút ngắn độ dài"], "dap_an": 0, "giai": "Diễn đạt chừng mực, có căn cứ giúp lập luận vững vàng và khách quan hơn."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản, khi đề bài hỏi \"Xác định phương thức biểu đạt chính\", ta cần:", "lua_chon": ["Nhận diện mục đích chủ đạo của cả văn bản (tự sự, miêu tả, biểu cảm, nghị luận, thuyết minh/thông tin)", "Chọn ngẫu nhiên một phương thức", "Liệt kê đủ cả 6 phương thức", "Chỉ nhìn vào câu đầu tiên"], "dap_an": 0, "giai": "Phương thức biểu đạt chính chi phối cấu trúc và cách triển khai toàn văn bản."},
        {"hoi": "Kì 2 - Khi một văn bản tự sự có lồng ghép yếu tố biểu cảm, đoạn biểu cảm thường xuất hiện ở đâu?", "lua_chon": ["Những khoảnh khắc bộc lộ tâm trạng, nỗi niềm, sự xúc động hoặc suy ngẫm sâu của nhân vật/người kể", "Chỉ ở mục lục", "Ở phần chú thích nguồn", "Không bao giờ xuất hiện"], "dap_an": 0, "giai": "Yếu tố biểu cảm làm nổi bật chiều sâu tâm hồn và cảm xúc trước sự biến cố hoặc cảnh vật."},
        {"hoi": "Kì 2 - Trong bài viết nghị luận văn học, khi đánh giá khái quát giá trị của một tác phẩm, ta thường nhìn vào:", "lua_chon": ["Giá trị nội dung tư tưởng và giá trị nghệ thuật đặc sắc của tác phẩm", "Số lượng trang sách", "Màu sắc bìa sách", "Giá bán của tác phẩm"], "dap_an": 0, "giai": "Đánh giá tác phẩm luôn gắn kết cả phương diện nội dung lẫn nghệ thuật."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận về một vấn đề gần gũi với học sinh (như áp lực học tập, sử dụng mạng xã hội...), cách lập luận hiệu quả là:", "lua_chon": ["Xuất phát từ thực tế gần gũi, chỉ ra nguyên nhân – tác động và đề xuất cách ứng xử cân bằng, tích cực", "Nói chung chung không liên quan đời sống học sinh", "Chỉ liệt kê tiêu cực mà không có hướng giải quyết", "Viết lan man sang chuyện khác"], "dap_an": 0, "giai": "Bám sát thực tế đời sống học đường và đưa ra hướng tiếp cận cân bằng sẽ rất thuyết phục."},
        {"hoi": "Kì 2 - Trong quá trình ôn thi vào 10, việc hệ thống hóa kiến thức theo sơ đồ hoặc bảng tóm tắt giúp:", "lua_chon": ["Nhìn bao quát mối liên hệ giữa các phần kiến thức và ghi nhớ lâu hơn", "Thay thế hoàn toàn việc luyện đề", "Làm rối kiến thức", "Chỉ dùng để trang trí"], "dap_an": 0, "giai": "Hệ thống hóa giúp liên kết kiến thức rời rạc thành mạng lưới rõ ràng, dễ ôn lại trước kì thi."},
        {"hoi": "Kì 2 - Trong câu hỏi đọc hiểu yêu cầu \"Tìm từ ngữ/hình ảnh trong văn bản...\", nguyên tắc quan trọng nhất là:", "lua_chon": ["Trích đúng, đủ từ ngữ hoặc hình ảnh có mặt trong ngữ liệu được cung cấp", "Tự nghĩ từ mới không có trong văn bản", "Đổi từ ngữ sang đồng nghĩa rồi nhận là có trong văn bản", "Bỏ qua yêu cầu trích dẫn"], "dap_an": 0, "giai": "Câu hỏi trích xuất từ ngữ/hình ảnh đòi hỏi bám sát chính xác ngữ liệu của đề."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận xã hội, việc kiểm tra xem đoạn văn đã \"đủ một đoạn\" chưa có nghĩa là:", "lua_chon": ["Viết lùi đầu dòng ở đầu đoạn, không xuống dòng giữa đoạn và kết thúc bằng dấu chấm ở cuối đoạn", "Xuống dòng liên tục sau mỗi câu", "Chia thành 3 đoạn nhỏ", "Không cần dấu chấm kết thúc"], "dap_an": 0, "giai": "Hình thức một đoạn văn chuẩn đảm bảo liền mạch, không ngắt dòng giữa chừng."},
        {"hoi": "Kì 2 - Trong văn bản nghị luận, khi phản bác một quan điểm sai lệch hoặc phiến diện, ta nên:", "lua_chon": ["Nêu rõ quan điểm cần phản bác, dùng lí lẽ và dẫn chứng chỉ ra điểm bất hợp lí rồi khẳng định quan điểm đúng", "Dùng lời lẽ xúc phạm cá nhân", "Bỏ qua không nhắc tới", "Nói vòng vo không rõ ý"], "dap_an": 0, "giai": "Phản bác chặt chẽ dựa trên lí lẽ và dẫn chứng giúp lập luận sắc bén và khách quan."},
        {"hoi": "Kì 2 - Khi đọc một văn bản có yếu tố nghị luận xen lẫn tự sự, người đọc cần phân biệt:", "lua_chon": ["Đâu là sự việc/câu chuyện được kể, đâu là ý kiến/bài học rút ra từ câu chuyện đó", "Chỉ xem dấu chấm câu", "Không cần phân biệt", "Đếm số dòng"], "dap_an": 0, "giai": "Phân biệt sự việc và ý kiến bàn luận giúp nắm đúng bản chất từng phần trong văn bản."},
        {"hoi": "Kì 2 - Trong bài viết nghị luận văn học, khi phân tích một hình tượng hoặc chi tiết, tránh lối viết \"diễn xuôi ý thơ/ý truyện\" nghĩa là:", "lua_chon": ["Không chỉ kể/dịch lại nội dung câu thơ/câu văn mà phải phân tích nghệ thuật, ý nghĩa và tác dụng biểu đạt", "Không cần nhắc đến nội dung câu thơ/câu văn", "Chỉ viết một câu ngắn", "Bỏ qua phần kết"], "dap_an": 0, "giai": "Phân tích phải đi sâu vào cách thể hiện và tầng ý nghĩa chứ không dừng ở kể lại nội dung."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận xã hội, nếu dẫn chứng quá cũ hoặc không còn phù hợp bối cảnh hiện tại, ta nên:", "lua_chon": ["Ưu tiên dẫn chứng xác thực, thời sự hoặc phổ quát, phù hợp với vấn đề cần chứng minh", "Dùng dẫn chứng sai lệch thông tin", "Bỏ hoàn toàn dẫn chứng", "Kể chuyện dài dòng không liên quan"], "dap_an": 0, "giai": "Dẫn chứng phù hợp thời điểm và bám sát luận điểm sẽ tăng tính thuyết phục."},
        {"hoi": "Kì 2 - Khi làm bài kiểm tra hoặc thi thử vào 10, việc dành 5–10 phút cuối giờ để rà soát lại toàn bộ bài giúp:", "lua_chon": ["Phát hiện lỗi bỏ sót câu hỏi, sai chính tả, nhầm đáp án hoặc thiếu ý quan trọng", "Làm rối thêm bài đã làm", "Không có tác dụng gì", "Phải viết lại từ đầu"], "dap_an": 0, "giai": "Rà soát cuối giờ là bước quan trọng để tránh mất điểm đáng tiếc vì sơ suất."},
        {"hoi": "Kì 2 - Trong đọc hiểu văn bản, khi gặp một từ ngữ mang sắc thái biểu cảm mạnh (như \"xót xa\", \"nhói lòng\", \"rạng rỡ\", \"bừng sáng\"), ta cần chú ý:", "lua_chon": ["Sắc thái tình cảm và mức độ cảm xúc mà từ ngữ đó góp phần tạo nên trong câu/đoạn", "Chỉ tìm độ dài từ", "Bỏ qua không phân tích", "Đổi thành từ trung tính"], "dap_an": 0, "giai": "Từ giàu sắc thái biểu cảm là chìa khóa giúp nhận diện tâm trạng và thái độ của người viết."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận về một giá trị sống tích cực (như lòng nhân ái, sự sẻ chia, tinh thần cầu tiến), điểm mấu chốt để bài viết hay là:", "lua_chon": ["Nói chân thành, cụ thể, có dẫn chứng sống động và liên hệ được với hành động thực tế của bản thân", "Dùng lời lẽ sáo rỗng, hô hào chung chung", "Kể chuyện dài dòng không chốt ý", "Thiếu sự gắn kết giữa các câu"], "dap_an": 0, "giai": "Sự chân thành, lập luận rõ ràng và dẫn chứng thiết thực luôn tạo sức thuyết phục bền vững."},
        {"hoi": "Kì 2 - Trong một đoạn văn nghị luận, nếu thiếu câu chủ đề hoặc câu chủ đề đặt chưa rõ ràng, người đọc dễ:", "lua_chon": ["Khó nắm bắt ngay luận điểm chính mà đoạn văn đang tập trung làm rõ", "Hiểu sâu hơn ý tác giả", "Tăng tính khách quan", "Không ảnh hưởng gì"], "dap_an": 0, "giai": "Câu chủ đề rõ ràng giúp định hướng mạch lập luận ngay từ đầu hoặc chốt ý trọng tâm."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, việc luyện tập viết đoạn văn nghị luận xã hội đều đặn giúp rèn kĩ năng gì?", "lua_chon": ["Tư duy phản biện, lập luận chặt chẽ, diễn đạt cô đọng và kiểm soát tốt dung lượng khoảng 200 chữ", "Chỉ rèn tốc độ chép bài", "Giảm khả năng phân tích", "Không cần chú ý bố cục"], "dap_an": 0, "giai": "Luyện viết thường xuyên giúp trình bày ý kiến mạch lạc, ngắn gọn và giàu sức thuyết phục."},
        {"hoi": "Kì 2 - Khi đọc hiểu văn bản văn học, việc đặt câu hỏi \"Vì sao tác giả lại chọn hình ảnh/chi tiết này?\" giúp:", "lua_chon": ["Đi sâu vào dụng ý nghệ thuật và tầng ý nghĩa tư tưởng đằng sau chi tiết", "Bỏ qua chi tiết đó", "Làm câu trả lời dài dòng vô ích", "Thay đổi nội dung truyện"], "dap_an": 0, "giai": "Câu hỏi về dụng ý nghệ thuật giúp kết nối chi tiết cụ thể với chủ đề chung của tác phẩm."},
        {"hoi": "Kì 2 - Trong một văn bản thông tin, nếu có nhiều số liệu phức tạp, cách trình bày dễ hiểu nhất khi tóm tắt là:", "lua_chon": ["Nêu bật con số tiêu biểu, xu hướng chính và ý nghĩa của số liệu thay vì chép lại toàn bộ bảng số", "Chép từng con số rời rạc không giải thích", "Tự làm tròn sai lệch bản chất", "Bỏ qua toàn bộ số liệu"], "dap_an": 0, "giai": "Tóm tắt thông tin định lượng cần chắt lọc xu hướng và ý nghĩa cốt lõi."},
        {"hoi": "Kì 2 - Khi viết đoạn văn nghị luận, việc giữ sự thống nhất về ngôi xưng và thái độ trình bày giúp:", "lua_chon": ["Đoạn văn liền mạch, nhất quán và chuyên nghiệp hơn", "Làm câu văn rời rạc", "Giảm tính thuyết phục", "Gây khó hiểu"], "dap_an": 0, "giai": "Sự nhất quán trong cách diễn đạt giúp mạch văn trôi chảy và dễ theo dõi."},
        {"hoi": "Kì 2 - Trong ôn thi vào 10, khi đã nắm vững phương pháp làm từng dạng câu hỏi (nhận biết, thông hiểu, vận dụng), bước tiếp theo nên làm là:", "lua_chon": ["Luyện đề tổng hợp sát cấu trúc, rà soát lại các dạng câu hay sai và trau dồi thêm vốn dẫn chứng, từ vựng", "Ngừng ôn tập hoàn toàn", "Chỉ học mẹo không hiểu bản chất", "Bỏ qua phần tự luận"], "dap_an": 0, "giai": "Luyện đề tổng hợp kết hợp bù đắp phần hay sai sẽ giúp bạn tự tin và ổn định phong độ khi vào phòng thi."}
    ]},
    "anh": {"ten": "Tiếng Anh", "icon": "🇬🇧", "thoi_gian": 15, "cau": [
{"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: c[a]ke, n[a]me, m[a]p, l[a]ke.", "lua_chon": ["cake", "name", "map", "lake"], "dap_an": 2, "giai": "'Map' phát âm là /æ/, các từ còn lại phát âm là /eɪ/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: w[a]nt, w[a]sh, w[a]tch, w[a]ter.", "lua_chon": ["want", "wash", "watch", "water"], "dap_an": 3, "giai": "'Water' phát âm là /ɔː/ hoặc /ɑː/, các từ còn lại thường phát âm là /ɒ/ (Anh-Anh)."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: book[s], pen[s], lamp[s], hat[s].", "lua_chon": ["books", "pens", "lamps", "hats"], "dap_an": 1, "giai": "'Pens' kết thúc bằng phụ âm hữu thanh /n/ nên '-s' đọc là /z/; các từ còn lại đọc là /s/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: play[ed], watch[ed], wash[ed], stopp[ed].", "lua_chon": ["played", "watched", "washed", "stopped"], "dap_an": 0, "giai": "'Played' đọc là /d/; 'watched', 'washed', 'stopped' đọc là /t/."},
        {"hoi": "Kì 1 - Choose the word whose underlined part is pronounced differently from the others: [th]ank, [th]ink, [th]ey, [th]ing.", "lua_chon": ["thank", "think", "they", "thing"], "dap_an": 2, "giai": "'They' phát âm là /ð/, các từ còn lại phát âm là /θ/."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: visit, happen, enjoy, open.", "lua_chon": ["visit", "happen", "enjoy", "open"], "dap_an": 2, "giai": "'Enjoy' nhấn trọng âm âm tiết 2; 'visit', 'happen', 'open' nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: student, teacher, invite, farmer.", "lua_chon": ["student", "teacher", "invite", "farmer"], "dap_an": 2, "giai": "'Invite' nhấn âm tiết 2; các danh từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: history, library, important, family.", "lua_chon": ["history", "library", "important", "family"], "dap_an": 2, "giai": "'Important' nhấn âm tiết 2; các từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: festival, tradition, celebrate, cultural.", "lua_chon": ["festival", "tradition", "celebrate", "cultural"], "dap_an": 1, "giai": "'Tradition' nhấn âm tiết 2; các từ còn lại nhấn âm tiết 1."},
        {"hoi": "Kì 1 - Choose the word with a different stress pattern: pollution, recycle, environment, festival.", "lua_chon": ["pollution", "recycle", "environment", "festival"], "dap_an": 3, "giai": "'Festival' nhấn âm tiết 1; các từ còn lại nhấn âm tiết 2."},
        {"hoi": "Kì 1 - Nam ______ in this neighborhood since 2018.", "lua_chon": ["lives", "lived", "has lived", "is living"], "dap_an": 2, "giai": "Có 'since 2018' và hành động kéo dài đến hiện tại -> thì Hiện tại hoàn thành (has lived)."},
        {"hoi": "Kì 1 - When I arrived at the station, the train ______.", "lua_chon": ["leaves", "has left", "had left", "was leaving"], "dap_an": 2, "giai": "Hành động tàu rời ga xảy ra trước một thời điểm/hành động trong quá khứ -> Quá khứ hoàn thành (had left)."},
        {"hoi": "Kì 1 - While we ______ in the park, it started to rain heavily.", "lua_chon": ["walk", "walked", "were walking", "have walked"], "dap_an": 2, "giai": "Hành động đang diễn ra trong quá khứ thì hành động khác xen vào -> Quá khứ tiếp diễn (were walking)."},
        {"hoi": "Kì 1 - She asked me where I ______ my summer holiday.", "lua_chon": ["spend", "will spend", "spent", "am spending"], "dap_an": 2, "giai": "Câu gián tiếp tường thuật ở thì quá khứ ('asked') -> lùi thì về Quá khứ đơn (spent)."},
        {"hoi": "Kì 1 - The teacher told us ______ noise in the classroom.", "lua_chon": ["not make", "not to make", "don't make", "making not"], "dap_an": 1, "giai": "Câu mệnh lệnh gián tiếp phủ định dùng cấu trúc 'tell someone not to do something'."},
        {"hoi": "Kì 1 - If you don't hurry, you ______ the school bus.", "lua_chon": ["miss", "missed", "will miss", "would miss"], "dap_an": 2, "giai": "Câu điều kiện loại 1 diễn tả sự việc có thể xảy ra ở hiện tại/tương lai: If + S + V(hiện tại), S + will + V."},
        {"hoi": "Kì 1 - This is the most interesting book ______ I have ever read.", "lua_chon": ["who", "whom", "which", "that"], "dap_an": 3, "giai": "Sau so sánh nhất ('the most interesting') ưu tiên dùng đại từ quan hệ 'that'."},
        {"hoi": "Kì 1 - The girl ______ is standing next to Lan is our new classmate.", "lua_chon": ["which", "who", "whom", "whose"], "dap_an": 1, "giai": "'The girl' là người và làm chủ ngữ cho mệnh đề quan hệ -> dùng 'who'."},
        {"hoi": "Kì 1 - English ______ widely in many countries around the world.", "lua_chon": ["speaks", "spoke", "is spoken", "has spoken"], "dap_an": 2, "giai": "Chủ ngữ 'English' chịu tác động của hành động và là sự thật hiển nhiên -> Bị động hiện tại đơn (is spoken)."},
        {"hoi": "Kì 1 - A new library ______ in our town last year.", "lua_chon": ["builds", "built", "was built", "has built"], "dap_an": 2, "giai": "Dấu hiệu 'last year' + nghĩa bị động -> Quá khứ đơn bị động (was built)."},
        {"hoi": "Kì 1 - My brother is interested in ______ old stamps.", "lua_chon": ["collect", "collecting", "collected", "to collect"], "dap_an": 1, "giai": "Sau giới từ 'in' dùng danh động từ (V-ing): collecting."},
        {"hoi": "Kì 1 - We suggest ______ public transport to reduce air pollution.", "lua_chon": ["use", "to use", "using", "used"], "dap_an": 2, "giai": "Cấu trúc 'suggest + V-ing' dùng để đề xuất một hành động chung."},
        {"hoi": "Kì 1 - Lan is ______ than her sister at playing the piano.", "lua_chon": ["good", "better", "best", "well"], "dap_an": 1, "giai": "So sánh hơn của tính từ bất quy tắc 'good' là 'better'."},
        {"hoi": "Kì 1 - Today is ______ than yesterday because of the cold wind.", "lua_chon": ["cold", "colder", "coldest", "more cold"], "dap_an": 1, "giai": "So sánh hơn với tính từ ngắn 'cold' thêm '-er' -> colder."},
        {"hoi": "Kì 1 - There isn't ______ milk left in the fridge.", "lua_chon": ["some", "any", "many", "few"], "dap_an": 1, "giai": "'Milk' là danh từ không đếm được và câu ở thể phủ định -> dùng 'any'."},
        {"hoi": "Kì 1 - How ______ students are there in your class?", "lua_chon": ["much", "many", "long", "often"], "dap_an": 1, "giai": "'Students' là danh từ đếm được số nhiều -> hỏi số lượng dùng 'How many'."},
        {"hoi": "Kì 1 - You ______ wear a helmet when riding a motorbike in Vietnam.", "lua_chon": ["must", "may", "might", "could"], "dap_an": 0, "giai": "'Must' diễn tả quy định, sự bắt buộc rõ ràng."},
        {"hoi": "Kì 1 - You ______ stay up too late before an important exam.", "lua_chon": ["should", "shouldn't", "must", "can"], "dap_an": 1, "giai": "Lời khuyên không nên làm gì -> 'shouldn't'."},
        {"hoi": "Kì 1 - Ba: \"Would you like a cup of tea?\" - Minh: \"______\"", "lua_chon": ["Yes, I would like.", "Yes, please. That sounds nice.", "No, I don't.", "I'm fine, thanks."], "dap_an": 1, "giai": "Đáp lại lời mời lịch sự một cách tự nhiên -> 'Yes, please. That sounds nice.'"},
        {"hoi": "Kì 1 - Mai: \"Thank you very much for helping me with my homework.\" - Hoa: \"______\"", "lua_chon": ["You're welcome.", "Yes, I do.", "No problem at all is wrong.", "I don't mind."], "dap_an": 0, "giai": "Đáp lại lời cảm ơn phổ biến và lịch sự nhất -> 'You're welcome.'"},
        {"hoi": "Kì 1 - Local artisans help ______ traditional crafts in our village.", "lua_chon": ["preserve", "destroy", "forget", "waste"], "dap_an": 0, "giai": "'Preserve' nghĩa là bảo tồn, gìn giữ nghề thủ công truyền thống."},
        {"hoi": "Kì 1 - Air ______ is a serious problem in big cities with heavy traffic.", "lua_chon": ["pollution", "solution", "celebration", "decoration"], "dap_an": 0, "giai": "'Air pollution' là ô nhiễm không khí."},
        {"hoi": "Kì 1 - Turning off lights when leaving a room helps ______ electricity.", "lua_chon": ["save", "spend", "lose", "pollute"], "dap_an": 0, "giai": "'Save electricity' nghĩa là tiết kiệm điện."},
        {"hoi": "Kì 1 - A good ______ between study and relaxation helps students stay healthy.", "lua_chon": ["balance", "problem", "noise", "mistake"], "dap_an": 0, "giai": "'Balance between A and B' nghĩa là sự cân bằng giữa A và B."},
        {"hoi": "Kì 1 - She has a very ______ lifestyle; she exercises every morning and eats healthy food.", "lua_chon": ["healthy", "lazy", "careless", "noisy"], "dap_an": 0, "giai": "Lối sống lành mạnh, tốt cho sức khỏe -> 'healthy lifestyle'."},
        {"hoi": "Kì 1 - Teenagers sometimes feel ______ when exams are coming soon.", "lua_chon": ["stressed", "relaxing", "boredom", "peace"], "dap_an": 0, "giai": "'Stressed' (tính từ) diễn tả cảm giác căng thẳng, áp lực."},
        {"hoi": "Kì 1 - We should ______ plastic bags and use reusable shopping bags instead.", "lua_chon": ["reduce", "increase", "throw", "burn"], "dap_an": 0, "giai": "'Reduce plastic bags' nghĩa là giảm sử dụng túi ni-lông."},
        {"hoi": "Kì 1 - ______ is the process of making used materials into new products.", "lua_chon": ["Recycling", "Farming", "Traveling", "Camping"], "dap_an": 0, "giai": "'Recycling' là tái chế."},
        {"hoi": "Kì 1 - The museum is famous for its ______ artifacts from ancient times.", "lua_chon": ["valuable", "empty", "broken", "cheap"], "dap_an": 0, "giai": "'Valuable artifacts' là những hiện vật có giá trị."},
        {"hoi": "Kì 1 - He works very ______ so that he can pass the entrance exam.", "lua_chon": ["hard", "hardly", "harder", "hardest"], "dap_an": 0, "giai": "'Hard' (trạng từ) nghĩa là chăm chỉ, tích cực; 'hardly' mang nghĩa phủ định 'hầu như không'."},
        {"hoi": "Kì 1 - They ______ to Da Nang for their family vacation two weeks ago.", "lua_chon": ["go", "went", "have gone", "are going"], "dap_an": 1, "giai": "'Two weeks ago' là mốc thời gian quá khứ xác định -> Quá khứ đơn (went)."},
        {"hoi": "Kì 1 - I haven't seen my cousin ______ last Tet holiday.", "lua_chon": ["for", "since", "in", "at"], "dap_an": 1, "giai": "'Since + mốc thời gian' (last Tet holiday)."},
        {"hoi": "Kì 1 - We have been best friends ______ five years.", "lua_chon": ["since", "for", "during", "from"], "dap_an": 1, "giai": "'For + khoảng thời gian' (five years)."},
        {"hoi": "Kì 1 - The man ______ car was parked outside is our new neighbor.", "lua_chon": ["who", "whom", "whose", "which"], "dap_an": 2, "giai": "Chỉ sự sở hữu ('car' thuộc về người đàn ông) -> dùng 'whose'."},
        {"hoi": "Kì 1 - Do you know the place ______ they held the festival last month?", "lua_chon": ["where", "which", "who", "when"], "dap_an": 0, "giai": "'The place' chỉ địa điểm, trong mệnh đề có chủ ngữ và động từ hoàn chỉnh -> dùng 'where'."},
        {"hoi": "Kì 1 - If we plant more trees, the air ______ fresher.", "lua_chon": ["becomes", "became", "will become", "would become"], "dap_an": 2, "giai": "Câu điều kiện loại 1: If + S + V(hiện tại), S + will + V."},
        {"hoi": "Kì 1 - Neither Peter nor his brothers ______ at home right now.", "lua_chon": ["is", "are", "was", "be"], "dap_an": 1, "giai": "Với 'Neither... nor...', động từ chia theo chủ ngữ gần nhất ('his brothers' số nhiều) -> 'are'."},
        {"hoi": "Kì 1 - Both Lan and Nga ______ to the English club every Friday.", "lua_chon": ["go", "goes", "going", "gone"], "dap_an": 0, "giai": "'Both A and B' luôn đi với động từ số nhiều -> 'go'."},
        {"hoi": "Kì 1 - She spoke so ______ that everyone in the room could hear her clearly.", "lua_chon": ["loudly", "loud", "louder", "loudness"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'spoke' dùng trạng từ 'loudly'."},
        {"hoi": "Kì 1 - It was such a ______ movie that we watched it twice.", "lua_chon": ["fascinating", "fascinated", "fascinate", "fascination"], "dap_an": 0, "giai": "Tính từ đuôi '-ing' ('fascinating') miêu tả tính chất của bộ phim."},
        {"hoi": "Kì 1 - We were ______ by the beauty of the sunset over the mountains.", "lua_chon": ["amazed", "amazing", "amaze", "amazement"], "dap_an": 0, "giai": "Tính từ đuôi '-ed' ('amazed') diễn tả cảm xúc của con người."},
        {"hoi": "Kì 1 - Could you give me some ______ on how to learn vocabulary effectively?", "lua_chon": ["advice", "advices", "advise", "adviser"], "dap_an": 0, "giai": "'Advice' (lời khuyên) là danh từ không đếm được, không thêm '-s'."},
        {"hoi": "Kì 1 - Please ______ the form carefully before submitting it.", "lua_chon": ["fill in", "look for", "turn off", "give up"], "dap_an": 0, "giai": "'Fill in (the form)' nghĩa là điền thông tin vào mẫu đơn."},
        {"hoi": "Kì 1 - Don't ______ hope; keep practicing and you will improve.", "lua_chon": ["give up", "put on", "take off", "wake up"], "dap_an": 0, "giai": "'Give up' nghĩa là từ bỏ."},
        {"hoi": "Kì 1 - Public libraries provide free ______ to books and digital resources.", "lua_chon": ["access", "accident", "activity", "address"], "dap_an": 0, "giai": "'Access to something' nghĩa là quyền/sự tiếp cận với điều gì."},
        {"hoi": "Kì 1 - Traditional festivals are an important part of our cultural ______.", "lua_chon": ["heritage", "weather", "traffic", "furniture"], "dap_an": 0, "giai": "'Cultural heritage' là di sản văn hóa."},
        {"hoi": "Kì 1 - The local community organized a clean-up day to ______ the beach.", "lua_chon": ["protect", "damage", "pollute", "ignore"], "dap_an": 0, "giai": "'Protect the beach' nghĩa là bảo vệ bãi biển."},
        {"hoi": "Kì 1 - Learning a foreign language requires patience and regular ______.", "lua_chon": ["practice", "noise", "trouble", "delay"], "dap_an": 0, "giai": "'Regular practice' là sự luyện tập thường xuyên."},
        {"hoi": "Kì 1 - He forgot to set his alarm, so he ______ late for school.", "lua_chon": ["woke up", "got up", "turned up", "gave up"], "dap_an": 1, "giai": "'Get up late' (hoặc 'wake up late') diễn tả dậy muộn; ở đây 'get up late' sát nghĩa dậy trễ giờ học."},
        {"hoi": "Kì 1 - This smartphone is much ______ than the old one I used last year.", "lua_chon": ["modern", "more modern", "most modern", "modernly"], "dap_an": 1, "giai": "Tính từ dài 'modern' dùng so sánh hơn với 'more modern'."},
        {"hoi": "Kì 1 - Among the three students, Linh runs the ______.", "lua_chon": ["fast", "faster", "fastest", "more fast"], "dap_an": 2, "giai": "So sánh nhất trong nhóm 3 người dùng 'the fastest'."},
        {"hoi": "Kì 1 - \"Let's go to the bookshop this afternoon.\" - \"______\"", "lua_chon": ["That's a great idea!", "Yes, I can.", "No, I haven't.", "It's five kilometers."], "dap_an": 0, "giai": "Đồng tình với lời rủ/đề xuất -> 'That's a great idea!'."},
        {"hoi": "Kì 1 - \"How far is it from your house to school?\" - \"______\"", "lua_chon": ["About two kilometers.", "For two hours.", "Every morning.", "By bicycle."], "dap_an": 0, "giai": "Câu hỏi khoảng cách ('How far') trả lời bằng quãng đường -> 'About two kilometers.'."},
        {"hoi": "Kì 1 - \"How often do you go to the library?\" - \"______\"", "lua_chon": ["Twice a week.", "Last Sunday.", "Very interesting.", "At the corner."], "dap_an": 0, "giai": "Câu hỏi tần suất ('How often') trả lời bằng mức độ thường xuyên -> 'Twice a week.'."},
        {"hoi": "Kì 1 - \"Why don't we take part in the green campaign?\" - \"______\"", "lua_chon": ["Good idea! Count me in.", "Yes, I am.", "Two days ago.", "It's over there."], "dap_an": 0, "giai": "Đáp lại lời gợi ý tham gia hoạt động một cách hào hứng -> 'Good idea! Count me in.'."},
        {"hoi": "Kì 1 - The ______ of living in the countryside is peace and fresh air.", "lua_chon": ["advantage", "disadvantage", "crowdedness", "pollution"], "dap_an": 0, "giai": "Không khí trong lành và yên bình là ưu điểm ('advantage')."},
        {"hoi": "Kì 1 - Heavy traffic during rush hour is a common ______ in big cities.", "lua_chon": ["issue", "holiday", "gift", "song"], "dap_an": 0, "giai": "'Issue' (vấn đề) phù hợp với tình trạng ùn tắc giờ cao điểm."},
        {"hoi": "Kì 1 - Students should manage their time ______ to avoid last-minute stress.", "lua_chon": ["effectively", "effect", "effective", "effectiveness"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'manage' dùng trạng từ 'effectively'."},
        {"hoi": "Kì 1 - Reading English stories is a helpful way to ______ your vocabulary.", "lua_chon": ["expand", "lose", "hide", "break"], "dap_an": 0, "giai": "'Expand vocabulary' nghĩa là mở rộng vốn từ vựng."},
        {"hoi": "Kì 1 - The festival attracts thousands of ______ every spring.", "lua_chon": ["visitors", "drivers", "doctors", "farmers"], "dap_an": 0, "giai": "Lễ hội thu hút hàng nghìn du khách/khách tham quan ('visitors')."},
        {"hoi": "Kì 1 - We need to ______ more information before making a final decision.", "lua_chon": ["gather", "waste", "forget", "cancel"], "dap_an": 0, "giai": "'Gather information' nghĩa là thu thập thông tin."},
        {"hoi": "Kì 1 - She is very ______; she always helps classmates who struggle with lessons.", "lua_chon": ["helpful", "selfish", "impolite", "careless"], "dap_an": 0, "giai": "Hay giúp đỡ bạn bè là người tốt bụng, hay giúp đỡ ('helpful')."},
        {"hoi": "Kì 1 - If it rains tomorrow, the outdoor match ______ postponed.", "lua_chon": ["is", "was", "will be", "has been"], "dap_an": 2, "giai": "Câu điều kiện loại 1 dạng bị động: If + S + V(hiện tại), S + will be + V3/ed."},
        {"hoi": "Kì 1 - My dad ______ in a bank for more than fifteen years.", "lua_chon": ["works", "worked", "has worked", "is working"], "dap_an": 2, "giai": "'For more than fifteen years' chỉ khoảng thời gian kéo dài tới hiện tại -> Hiện tại hoàn thành."},
        {"hoi": "Kì 1 - Tom said he ______ visit his grandparents the following weekend.", "lua_chon": ["will", "would", "can", "may"], "dap_an": 1, "giai": "Câu gián tiếp lùi thì 'will' -> 'would' ('the following weekend')."},
        {"hoi": "Kì 1 - The cake ______ by my mother looks delicious.", "lua_chon": ["making", "made", "make", "makes"], "dap_an": 1, "giai": "Rút gọn mệnh đề quan hệ bị động ('which was made') -> 'made'."},
        {"hoi": "Kì 1 - People who live in noisy areas may suffer from ______ problems.", "lua_chon": ["hearing", "cooking", "gardening", "painting"], "dap_an": 0, "giai": "Tiếng ồn lớn lâu ngày có thể gây ảnh hưởng đến thính giác ('hearing problems')."},
        {"hoi": "Kì 1 - Using solar energy helps reduce our dependence on ______ fuels.", "lua_chon": ["fossil", "fresh", "sweet", "soft"], "dap_an": 0, "giai": "'Fossil fuels' nghĩa là nhiên liệu hóa thạch."},
        {"hoi": "Kì 1 - A ______ is someone who travels to different places for pleasure.", "lua_chon": ["tourist", "mechanic", "architect", "chemist"], "dap_an": 0, "giai": "Người đi du lịch tham quan gọi là 'tourist'."},
        {"hoi": "Kì 1 - Good communication skills are essential for ______ teamwork.", "lua_chon": ["effective", "effectively", "effect", "ineffective"], "dap_an": 0, "giai": "Trước danh từ 'teamwork' cần tính từ 'effective'."},
        {"hoi": "Kì 1 - You should ______ attention to the teacher's instructions in class.", "lua_chon": ["pay", "make", "do", "take"], "dap_an": 0, "giai": "Cụm cố định 'pay attention to' nghĩa là chú ý tới."},
        {"hoi": "Kì 1 - We decided to ______ a picnic in the hills this Sunday.", "lua_chon": ["have", "do", "make", "get"], "dap_an": 0, "giai": "Cụm từ 'have a picnic' nghĩa là đi dã ngoại."},
        {"hoi": "Kì 1 - That song always ______ me of my childhood memories.", "lua_chon": ["reminds", "remembers", "thinks", "recalls"], "dap_an": 0, "giai": "'Remind someone of something' nghĩa là gợi cho ai nhớ tới điều gì."},
        {"hoi": "Kì 1 - Saving water is everyone's ______.", "lua_chon": ["responsibility", "responsible", "responsibly", "irresponsible"], "dap_an": 0, "giai": "Sau sở hữu cách 'everyone's' cần danh từ 'responsibility' (trách nhiệm)."},
        {"hoi": "Kì 1 - He apologized ______ arriving late for the meeting.", "lua_chon": ["for", "to", "with", "on"], "dap_an": 0, "giai": "Cấu trúc 'apologize to someone for doing something'."},
        {"hoi": "Kì 1 - The air in the mountains is ______ than in the city center.", "lua_chon": ["cleaner", "clean", "cleanest", "more clean"], "dap_an": 0, "giai": "So sánh hơn của tính từ ngắn 'clean' là 'cleaner'."},
        {"hoi": "Kì 1 - There are ______ apples in the basket; let's make an apple pie.", "lua_chon": ["a few", "a little", "much", "any"], "dap_an": 0, "giai": "'Apples' là danh từ đếm được số nhiều và mang nghĩa tích cực ('có một vài quả') -> 'a few'."},
        {"hoi": "Kì 1 - We have very ______ time left before the bell rings.", "lua_chon": ["little", "few", "many", "several"], "dap_an": 0, "giai": "'Time' không đếm được và mang nghĩa 'rất ít' -> 'little'."},
        {"hoi": "Kì 1 - She enjoys ______ books in a quiet corner of the library.", "lua_chon": ["reading", "read", "to reading", "readed"], "dap_an": 0, "giai": "'Enjoy + V-ing'."},
        {"hoi": "Kì 1 - They promised ______ us as soon as they arrived.", "lua_chon": ["calling", "to call", "call", "called"], "dap_an": 1, "giai": "'Promise + to V' (hứa làm gì)."},
        {"hoi": "Kì 1 - The project was ______ because of the bad weather.", "lua_chon": ["delayed", "improved", "celebrated", "invented"], "dap_an": 0, "giai": "'Delayed' nghĩa là bị trì hoãn."},
        {"hoi": "Kì 1 - Practicing speaking English every day helps build ______.", "lua_chon": ["confidence", "confident", "confidently", "unconfident"], "dap_an": 0, "giai": "Sau động từ 'build' cần danh từ 'confidence' (sự tự tin)."},
        {"hoi": "Kì 1 - People should ______ wild animals and their natural habitats.", "lua_chon": ["protect", "hunt", "harm", "destroy"], "dap_an": 0, "giai": "'Protect wild animals and their natural habitats' nghĩa là bảo vệ động vật hoang dã và môi trường sống tự nhiên."},
        {"hoi": "Kì 1 - The local market is ______ on weekends than on weekdays.", "lua_chon": ["busier", "busy", "busiest", "more busy"], "dap_an": 0, "giai": "Tính từ tận cùng '-y' đổi thành '-ier' trong so sánh hơn -> 'busier'."},
        {"hoi": "Kì 1 - \"What do you do in your free time?\" - \"______\"", "lua_chon": ["I usually listen to music and read.", "I'm twelve years old.", "It's next to the post office.", "Yes, I'd love to."], "dap_an": 0, "giai": "Trả lời câu hỏi về sở thích/hoạt động rảnh rỗi -> 'I usually listen to music and read.'."},
        {"hoi": "Kì 1 - \"Can you show me the way to the bus stop?\" - \"______\"", "lua_chon": ["Sure. Go straight and turn left.", "No, I don't like buses.", "Two dollars, please.", "Yesterday evening."], "dap_an": 0, "giai": "Đáp lại lời hỏi đường lịch sự -> 'Sure. Go straight and turn left.'."},
        {"hoi": "Kì 1 - Keeping your study desk tidy helps you ______ better.", "lua_chon": ["focus", "waste", "forget", "panic"], "dap_an": 0, "giai": "'Focus better' nghĩa là tập trung tốt hơn."},
        {"hoi": "Kì 1 - Which of the following is a renewable source of energy?", "lua_chon": ["Solar power", "Coal", "Petrol", "Natural gas"], "dap_an": 0, "giai": "'Solar power' (năng lượng mặt trời) là năng lượng tái tạo."},
        {"hoi": "Kì 1 - A ______ is a person who writes articles for newspapers or magazines.", "lua_chon": ["journalist", "dentist", "carpenter", "pilot"], "dap_an": 0, "giai": "Nhà báo/phóng viên viết bài cho báo chí là 'journalist'."},
        {"hoi": "Kì 1 - When reading a multiple-choice passage, looking for keywords in the question helps you ______.", "lua_chon": ["locate relevant information quickly", "skip the whole passage", "ignore the options", "change the title"], "dap_an": 0, "giai": "Xác định từ khóa giúp tìm nhanh đoạn chứa thông tin liên quan trong bài đọc."},
        {"hoi": "Kì 2 - I wish I ______ speak English as fluently as a native speaker.", "lua_chon": ["can", "could", "will", "am"], "dap_an": 1, "giai": "Câu ước ở hiện tại diễn tả điều chưa có thật ở hiện tại: S + wish + S + V(quá khứ đơn / could)."},
        {"hoi": "Kì 2 - She wishes she ______ more time to review for the entrance exam.", "lua_chon": ["has", "had", "will have", "is having"], "dap_an": 1, "giai": "Ước ở hiện tại ('more time' chưa có) -> dùng quá khứ đơn 'had'."},
        {"hoi": "Kì 2 - If I ______ a bird, I would fly around the world.", "lua_chon": ["am", "was", "were", "will be"], "dap_an": 2, "giai": "Câu điều kiện loại 2 (giả định trái thực tế ở hiện tại): trong văn chuẩn thường dùng 'were' cho mọi ngôi."},
        {"hoi": "Kì 2 - If he studied harder, he ______ better exam results.", "lua_chon": ["gets", "got", "will get", "would get"], "dap_an": 3, "giai": "Câu điều kiện loại 2: If + S + V(quá khứ đơn), S + would/could + V."},
        {"hoi": "Kì 2 - Although it rained heavily, they went on a camping trip. (Closest meaning)", "lua_chon": ["Despite the heavy rain, they went on a camping trip.", "Because it rained heavily, they stayed home.", "If it rained heavily, they would go.", "They didn't go because of the rain."], "dap_an": 0, "giai": "'Although + mệnh đề' tương đương với 'Despite/In spite of + cụm danh từ' ('Despite the heavy rain')."},
        {"hoi": "Kì 2 - Because the traffic was bad, we arrived late for school. (Closest meaning)", "lua_chon": ["Because of the bad traffic, we arrived late for school.", "Although the traffic was bad, we arrived on time.", "We arrived early because the traffic was good.", "If the traffic is bad, we arrive early."], "dap_an": 0, "giai": "'Because + mệnh đề' tương đương với 'Because of + cụm danh từ' ('Because of the bad traffic')."},
        {"hoi": "Kì 2 - The book ______ I bought yesterday is about science discoveries.", "lua_chon": ["who", "whom", "which", "where"], "dap_an": 2, "giai": "'The book' là vật -> dùng đại từ quan hệ 'which' (hoặc 'that')."},
        {"hoi": "Kì 2 - Da Nang, ______ is a coastal city in central Vietnam, attracts many tourists.", "lua_chon": ["which", "that", "who", "what"], "dap_an": 0, "giai": "Mệnh đề quan hệ không xác định (có dấu phẩy) chỉ vật -> dùng 'which', không dùng 'that'."},
        {"hoi": "Kì 2 - My father, ______ has taught math for 20 years, is very patient.", "lua_chon": ["who", "whom", "which", "whose"], "dap_an": 0, "giai": "Mệnh đề quan hệ có dấu phẩy chỉ người làm chủ ngữ -> dùng 'who'."},
        {"hoi": "Kì 2 - He asked me if I ______ to the concert the night before.", "lua_chon": ["go", "went", "had gone", "have gone"], "dap_an": 2, "giai": "'The night before' là dấu hiệu chuyển từ 'last night' trong lời nói gián tiếp -> lùi về Quá khứ hoàn thành (had gone)."},
        {"hoi": "Kì 2 - \"Why don't we plant more trees around the schoolyard?\" means:", "lua_chon": ["Let's plant more trees around the schoolyard.", "We mustn't plant trees.", "We planted trees yesterday.", "Trees are not necessary."], "dap_an": 0, "giai": "'Why don't we + V...?' là cấu trúc gợi ý/rủ rê tương đương 'Let's + V...'."},
        {"hoi": "Kì 2 - \"How about ______ a survey on students' reading habits?\"", "lua_chon": ["do", "to do", "doing", "did"], "dap_an": 2, "giai": "Cấu trúc 'How about + V-ing' dùng để đưa ra lời đề nghị."},
        {"hoi": "Kì 2 - Unless we protect the environment, natural resources ______ quickly.", "lua_chon": ["run out", "ran out", "will run out", "would run out"], "dap_an": 2, "giai": "'Unless' ≈ 'If... not'; mệnh đề chính dùng tương lai đơn 'will run out'."},
        {"hoi": "Kì 2 - \"Unless you work hard, you won't pass the test\" means:", "lua_chon": ["If you don't work hard, you won't pass the test.", "If you work hard, you won't pass the test.", "Because you work hard, you fail the test.", "You passed the test without working."], "dap_an": 0, "giai": "'Unless + mệnh đề khẳng định' = 'If + mệnh đề phủ định'."},
        {"hoi": "Kì 2 - It takes me about 30 minutes ______ to school every day. (Closest meaning)", "lua_chon": ["I spend about 30 minutes going to school every day.", "I take 30 minutes to go to school every week.", "Going to school takes me 30 hours.", "I don't go to school."], "dap_an": 0, "giai": "'It takes + sb + time + to V' ≈ 'S + spend + time + V-ing'."},
        {"hoi": "Kì 2 - The weather was so cold that we couldn't go swimming. (Closest meaning)", "lua_chon": ["It was such cold weather that we couldn't go swimming.", "The weather was too warm to swim.", "We went swimming because it was cold.", "The weather wasn't cold enough to swim."], "dap_an": 0, "giai": "'So + adj + that' tương đương với 'Such + (a/an) + adj + N + that'."},
        {"hoi": "Kì 2 - She is too young ______ this heavy box.", "lua_chon": ["carry", "carrying", "to carry", "carried"], "dap_an": 2, "giai": "Cấu trúc 'too + adj/adv + (for someone) + to V' (quá... để có thể làm gì)."},
        {"hoi": "Kì 2 - He is old enough ______ a motorbike safely.", "lua_chon": ["ride", "riding", "to ride", "rode"], "dap_an": 2, "giai": "Cấu trúc 'adj/adv + enough + (for someone) + to V' (đủ... để làm gì)."},
        {"hoi": "Kì 2 - I ______ to bed early last night so that I would feel refreshed today.", "lua_chon": ["go", "went", "have gone", "was going"], "dap_an": 1, "giai": "'Last night' + sự việc đã xảy ra -> Quá khứ đơn 'went'."},
        {"hoi": "Kì 2 - While my mother ______ dinner, my father was watering the plants.", "lua_chon": ["cooked", "was cooking", "cooks", "has cooked"], "dap_an": 1, "giai": "Hai hành động diễn ra song song trong quá khứ -> dùng Quá khứ tiếp diễn 'was cooking'."},
        {"hoi": "Kì 2 - The report ______ by the team before the deadline yesterday.", "lua_chon": ["finished", "was finished", "had been finished", "has finished"], "dap_an": 2, "giai": "Hành động hoàn tất trước một mốc trong quá khứ ('before the deadline yesterday') ở dạng bị động -> 'had been finished'."},
        {"hoi": "Kì 2 - All plastic waste must ______ properly to protect marine life.", "lua_chon": ["sort", "be sorted", "sorting", "sorted"], "dap_an": 1, "giai": "Động từ khuyết thiếu 'must' ở dạng bị động: 'must be + V3/ed' ('must be sorted')."},
        {"hoi": "Kì 2 - We are looking forward to ______ the entrance exam results.", "lua_chon": ["receive", "receiving", "received", "be received"], "dap_an": 1, "giai": "'Look forward to + V-ing' (mong chờ làm gì)."},
        {"hoi": "Kì 2 - She used ______ in a small village before moving to the city.", "lua_chon": ["live", "to live", "living", "lived"], "dap_an": 1, "giai": "'Used to + V' diễn tả thói quen hoặc trạng thái từng tồn tại trong quá khứ."},
        {"hoi": "Kì 2 - My sister is used to ______ up early for her morning classes.", "lua_chon": ["get", "getting", "got", "to get"], "dap_an": 1, "giai": "'Be used to + V-ing' diễn tả sự quen thuộc với việc gì ở hiện tại."},
        {"hoi": "Kì 2 - The more you practice reading comprehension, ______ you become at identifying main ideas.", "lua_chon": ["the good", "the better", "better", "the best"], "dap_an": 1, "giai": "So sánh kép: 'The + so sánh hơn + S + V, the + so sánh hơn + S + V'."},
        {"hoi": "Kì 2 - The harder we work now, ______ prepared we will be for Grade 10.", "lua_chon": ["more", "the more", "most", "much"], "dap_an": 1, "giai": "Cấu trúc so sánh kép 'The harder..., the more prepared...'."},
        {"hoi": "Kì 2 - Climate change has a negative ______ on agriculture and coastal areas.", "lua_chon": ["impact", "benefit", "celebration", "invention"], "dap_an": 0, "giai": "'Have an impact on' nghĩa là có tác động/ảnh hưởng tới."},
        {"hoi": "Kì 2 - Students should develop ______ thinking skills to solve problems logically.", "lua_chon": ["critical", "empty", "noisy", "careless"], "dap_an": 0, "giai": "'Critical thinking skills' nghĩa là kĩ năng tư duy phản biện."},
        {"hoi": "Kì 2 - Time management is a vital ______ for secondary school students.", "lua_chon": ["skill", "weather", "fruit", "ticket"], "dap_an": 0, "giai": "Quản lí thời gian là một kĩ năng quan trọng ('a vital skill')."},
        {"hoi": "Kì 2 - We can ______ energy by using LED bulbs and unplugging unused devices.", "lua_chon": ["conserve", "waste", "pollute", "destroy"], "dap_an": 0, "giai": "'Conserve energy' nghĩa là bảo tồn/tiết kiệm năng lượng."},
        {"hoi": "Kì 2 - Volunteering at a local shelter is a ______ experience for teenagers.", "lua_chon": ["meaningful", "meaningless", "harmful", "boring"], "dap_an": 0, "giai": "Hoạt động tình nguyện mang lại trải nghiệm ý nghĩa ('meaningful experience')."},
        {"hoi": "Kì 2 - Rapid urbanization can lead to overcrowding and ______ of infrastructure.", "lua_chon": ["pressure", "happiness", "silence", "vacation"], "dap_an": 0, "giai": "Đô thị hóa nhanh có thể tạo áp lực ('pressure') lên cơ sở hạ tầng."},
        {"hoi": "Kì 2 - Digital learning platforms make it easier for students to ______ study materials anytime.", "lua_chon": ["access", "lose", "hide", "break"], "dap_an": 0, "giai": "'Access study materials' nghĩa là truy cập tài liệu học tập."},
        {"hoi": "Kì 2 - Staying calm during a test helps you ______ careless mistakes.", "lua_chon": ["avoid", "make", "increase", "repeat"], "dap_an": 0, "giai": "'Avoid careless mistakes' nghĩa là tránh mắc lỗi bất cẩn."},
        {"hoi": "Kì 2 - He showed great ______ when facing unexpected difficulties in the competition.", "lua_chon": ["determination", "hesitation", "laziness", "confusion"], "dap_an": 0, "giai": "'Determination' nghĩa là sự quyết tâm, kiên định."},
        {"hoi": "Kì 2 - A balanced diet includes enough protein, vitamins, and ______.", "lua_chon": ["minerals", "rubbish", "traffic", "noise"], "dap_an": 0, "giai": "Chế độ ăn cân bằng cần đạm, vitamin và khoáng chất ('minerals')."},
        {"hoi": "Kì 2 - Doing regular physical exercise improves both physical health and ______ well-being.", "lua_chon": ["mental", "wooden", "plastic", "loud"], "dap_an": 0, "giai": "'Mental well-being' nghĩa là sức khỏe tinh thần."},
        {"hoi": "Kì 2 - The school organized a workshop to raise students' ______ about cyber safety.", "lua_chon": ["awareness", "pollution", "distance", "price"], "dap_an": 0, "giai": "'Raise awareness about' nghĩa là nâng cao nhận thức về."},
        {"hoi": "Kì 2 - If we don't stop cutting down forests, many species will lose their ______.", "lua_chon": ["habitats", "tickets", "menus", "uniforms"], "dap_an": 0, "giai": "Phá rừng khiến nhiều loài mất môi trường sống ('habitats')."},
        {"hoi": "Kì 2 - \"I've just passed the mock exam with a high score!\" - \"______\"", "lua_chon": ["Congratulations! You worked so hard.", "I'm sorry to hear that.", "It doesn't matter.", "No, thanks."], "dap_an": 0, "giai": "Chúc mừng khi bạn đạt kết quả tốt -> 'Congratulations! You worked so hard.'."},
        {"hoi": "Kì 2 - \"I'm afraid I can't join the trip this Sunday because I'm sick.\" - \"______\"", "lua_chon": ["Oh, I'm sorry to hear that. Get well soon!", "Great! See you there.", "Yes, I do.", "Two hours ago."], "dap_an": 0, "giai": "Thể hiện sự cảm thông và chúc mau khỏe khi người khác bị ốm -> 'Oh, I'm sorry to hear that. Get well soon!'."},
        {"hoi": "Kì 2 - \"Do you mind if I open the window? It's a bit stuffy here.\" - \"______\"", "lua_chon": ["Not at all. Go ahead.", "Yes, I would love to.", "Two kilometers.", "Last Monday."], "dap_an": 0, "giai": "'Not at all. Go ahead.' nghĩa là 'Không phiền đâu, cứ tự nhiên.'."},
        {"hoi": "Kì 2 - \"What do you think about learning English through songs and movies?\" - \"______\"", "lua_chon": ["I find it really engaging and effective.", "It's twenty past ten.", "At the bus station.", "Yes, I have."], "dap_an": 0, "giai": "Nêu quan điểm tích cực về phương pháp học -> 'I find it really engaging and effective.'."},
        {"hoi": "Kì 2 - In a reading passage, the word \"it\" in \"It helps students save time\" usually refers to:", "lua_chon": ["a noun or activity mentioned earlier in the sentence/preceding sentence", "the final punctuation mark", "the author's signature", "an unrelated topic"], "dap_an": 0, "giai": "Đại từ 'it' thường thay thế cho danh từ số ít hoặc hành động/sự việc đã nhắc tới trước đó."},
        {"hoi": "Kì 2 - When a reading question asks for the \"main idea\" of a paragraph, you should look for:", "lua_chon": ["the central message or topic that covers most of the sentences in the paragraph", "only a single minor detail", "the last word of the paragraph", "a guess outside the text"], "dap_an": 0, "giai": "Ý chính bao quát nội dung trọng tâm của đoạn văn chứ không chỉ là một chi tiết nhỏ."},
        {"hoi": "Kì 2 - If a word in a reading text is unfamiliar, what is a smart first step?", "lua_chon": ["Guess its meaning from the surrounding context and word parts before panicking", "Stop reading the entire passage", "Replace it with a random word", "Skip all questions"], "dap_an": 0, "giai": "Đoán nghĩa dựa vào ngữ cảnh xung quanh là kĩ năng quan trọng trong đọc hiểu tiếng Anh."},
        {"hoi": "Kì 2 - When a question asks \"Which of the following is NOT true according to the passage?\", you need to:", "lua_chon": ["find the statement that contradicts or is not supported by the text", "choose the first option immediately", "find the statement that matches the text", "ignore the passage"], "dap_an": 0, "giai": "Câu hỏi có 'NOT true' yêu cầu tìm phương án sai hoặc không đúng với nội dung bài đọc."},
        {"hoi": "Kì 2 - Why should you be careful with \"extreme words\" like \"always\", \"never\", or \"all\" in true/false/not given questions?", "lua_chon": ["Because absolute statements are often false unless clearly stated in the text", "Because they never appear in English tests", "Because they always mean the answer is A", "Because they change the verb tense"], "dap_an": 0, "giai": "Các từ mang tính tuyệt đối ('always', 'never', 'all') dễ làm câu khẳng định trở nên sai nếu bài đọc chỉ nêu mức độ tương đối."},
        {"hoi": "Kì 2 - She has lived in Hanoi ______ she graduated from university.", "lua_chon": ["for", "since", "when", "while"], "dap_an": 1, "giai": "'Since + mệnh đề quá khứ đơn' ('she graduated...') chỉ mốc thời điểm bắt đầu."},
        {"hoi": "Kì 2 - By the time we got to the cinema, the movie ______.", "lua_chon": ["starts", "started", "had started", "has started"], "dap_an": 2, "giai": "'By the time + S + V(quá khứ đơn)' -> mệnh đề còn lại dùng Quá khứ hoàn thành 'had started'."},
        {"hoi": "Kì 2 - This is the first time I ______ such a breathtaking view.", "lua_chon": ["see", "saw", "have seen", "had seen"], "dap_an": 2, "giai": "Cấu trúc 'This is the first time + S + have/has + V3/ed'."},
        {"hoi": "Kì 2 - You had better ______ an umbrella; it looks like rain.", "lua_chon": ["take", "to take", "taking", "took"], "dap_an": 0, "giai": "'Had better + V(nguyên mẫu không to)' diễn tả lời khuyên mạnh/nên làm gì."},
        {"hoi": "Kì 2 - I'd rather ______ at home and read than go out in this cold weather.", "lua_chon": ["stay", "to stay", "staying", "stayed"], "dap_an": 0, "giai": "'Would rather + V(nguyên mẫu không to)' (khi nói về bản thân ở hiện tại/tương lai)."},
        {"hoi": "Kì 2 - People ______ trees to prevent soil erosion and landslides.", "lua_chon": ["plant", "cut", "burn", "waste"], "dap_an": 0, "giai": "Trồng cây giúp chống xói mòn đất và sạt lở ('prevent soil erosion and landslides')."},
        {"hoi": "Kì 2 - Smart phones and laptops have changed the way we ______ and communicate.", "lua_chon": ["learn", "sleep", "eat", "walk"], "dap_an": 0, "giai": "Thiết bị số thay đổi cách con người học tập và giao tiếp ('learn and communicate')."},
        {"hoi": "Kì 2 - To improve your writing, you should check grammar, spelling, and ______.", "lua_chon": ["punctuation", "weather", "luggage", "furniture"], "dap_an": 0, "giai": "Khi soát bài viết cần kiểm tra ngữ pháp, chính tả và dấu câu ('punctuation')."},
        {"hoi": "Kì 2 - The teacher praised Minh for his ______ improvement in English.", "lua_chon": ["remarkable", "careless", "weak", "noisy"], "dap_an": 0, "giai": "'Remarkable improvement' nghĩa là sự tiến bộ đáng kể, nổi bật."},
        {"hoi": "Kì 2 - Renewable energy sources are ______ because they do not run out easily.", "lua_chon": ["sustainable", "harmful", "rare", "expensive"], "dap_an": 0, "giai": "'Sustainable' nghĩa là bền vững."},
        {"hoi": "Kì 2 - He couldn't attend the meeting because he was ______ with flu.", "lua_chon": ["down", "up", "off", "away"], "dap_an": 0, "giai": "Thành ngữ 'be down with (an illness/flu)' nghĩa là bị ốm/mắc bệnh."},
        {"hoi": "Kì 2 - Please ______ the volume; the baby is sleeping in the next room.", "lua_chon": ["turn down", "turn up", "look up", "put off"], "dap_an": 0, "giai": "'Turn down' nghĩa là vặn nhỏ âm lượng xuống."},
        {"hoi": "Kì 2 - We shouldn't ______ off our revision until the last week before the exam.", "lua_chon": ["put", "take", "get", "look"], "dap_an": 0, "giai": "'Put off' nghĩa là trì hoãn."},
        {"hoi": "Kì 2 - She always ______ up new words in a dictionary when she reads English articles.", "lua_chon": ["looks", "takes", "gives", "brings"], "dap_an": 0, "giai": "'Look up (a word)' nghĩa là tra cứu từ."},
        {"hoi": "Kì 2 - The city council plans to build more green parks for ______.", "lua_chon": ["residents", "passengers", "patients", "customers"], "dap_an": 0, "giai": "'Residents' là cư dân sinh sống tại thành phố."},
        {"hoi": "Kì 2 - Saving money from a young age helps build good financial ______.", "lua_chon": ["habits", "storms", " accidents", "borders"], "dap_an": 0, "giai": "'Financial habits' nghĩa là thói quen tài chính."},
        {"hoi": "Kì 2 - Although the test was challenging, most students completed it ______.", "lua_chon": ["successfully", "success", "successful", "succeed"], "dap_an": 0, "giai": "Bổ nghĩa cho động từ 'completed' dùng trạng từ 'successfully'."},
        {"hoi": "Kì 2 - Air quality in the area has improved ______ since the new regulations started.", "lua_chon": ["noticeably", "notice", "noticeable", "unnoticed"], "dap_an": 0, "giai": "Trạng từ 'noticeably' bổ nghĩa cho 'improved' (cải thiện rõ rệt)."},
        {"hoi": "Kì 2 - \"You don't need to bring a jacket; it's quite warm outside.\" - \"______\"", "lua_chon": ["Thanks for letting me know.", "Yes, I will.", "No, I haven't.", "Five o'clock."], "dap_an": 0, "giai": "Cảm ơn thông tin hữu ích -> 'Thanks for letting me know.'."},
        {"hoi": "Kì 2 - \"Sorry I'm late. The bus was stuck in traffic.\" - \"______\"", "lua_chon": ["Never mind. Let's start now.", "Yes, I am.", "Two kilometers.", "No, I don't."], "dap_an": 0, "giai": "Đáp lại lời xin lỗi đến muộn một cách nhẹ nhàng -> 'Never mind. Let's start now.'."},
        {"hoi": "Kì 2 - Which sentence correctly combines: \"The boy is very smart. He solved the puzzle quickly.\"", "lua_chon": ["The boy, who is very smart, solved the puzzle quickly.", "The boy which is very smart solved the puzzle quickly.", "The boy whom is very smart solved the puzzle quickly.", "The boy whose is very smart solved the puzzle quickly."], "dap_an": 0, "giai": "'The boy' là người và làm chủ ngữ -> dùng 'who'."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"She started learning English four years ago.\"", "lua_chon": ["She has learned English for four years.", "She stopped learning English four years ago.", "She will learn English in four years.", "She doesn't know English."], "dap_an": 0, "giai": "'Started ... four years ago' (đến nay vẫn tiếp diễn) = 'has learned ... for four years'."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"They will build a new bridge across the river.\"", "lua_chon": ["A new bridge will be built across the river.", "A new bridge is built across the river.", "A new bridge was built across the river.", "A new bridge has built across the river."], "dap_an": 0, "giai": "Chuyển sang bị động thì Tương lai đơn: 'will be + V3/ed' ('will be built')."},
        {"hoi": "Kì 2 - Which sentence is closest in meaning to: \"I don't have enough money to buy that laptop.\"", "lua_chon": ["I wish I had enough money to buy that laptop.", "I have enough money to buy that laptop.", "If I have money, I bought that laptop.", "I bought that laptop yesterday."], "dap_an": 0, "giai": "Diễn tả điều không có thật ở hiện tại bằng câu ước: 'I wish I had...'."},
        {"hoi": "Kì 2 - What is a good habit when doing a grammar exercise with time expressions?", "lua_chon": ["Identify time markers (since, for, ago, while, before) first to choose the right tense", "Ignore all time words in the sentence", "Guess randomly without checking subject-verb agreement", "Change the meaning of the sentence"], "dap_an": 0, "giai": "Nhận diện dấu hiệu thời gian và sự hòa hợp chủ ngữ – động từ giúp chọn đúng thì."},
        {"hoi": "Kì 2 - In English word formation, adding the prefix \"un-\" or \"im-\" to some adjectives usually creates:", "lua_chon": ["an opposite meaning (antonym)", "a plural noun", "a past participle", "a question tag"], "dap_an": 0, "giai": "Tiền tố phủ định như 'un-' (unhappy, unfair) hoặc 'im-' (impolite, impossible) tạo nghĩa trái ngược."},
        {"hoi": "Kì 2 - In English word formation, suffixes like \"-tion\", \"-ment\", and \"-ness\" often form:", "lua_chon": ["nouns", "prepositions", "conjunctions", "interjections"], "dap_an": 0, "giai": "Các hậu tố như '-tion' (pollution), '-ment' (improvement), '-ness' (happiness) thường tạo danh từ."},
        {"hoi": "Kì 2 - In English word formation, suffixes like \"-ful\", \"-less\", and \"-ous\" commonly form:", "lua_chon": ["adjectives", "verbs", "articles", "pronouns"], "dap_an": 0, "giai": "Các hậu tố như '-ful' (helpful), '-less' (careless), '-ous' (famous) thường tạo tính từ."},
        {"hoi": "Kì 2 - When completing a gap-fill sentence with a word from a given root (e.g., BEAUTY -> ______), what should you check?", "lua_chon": ["The part of speech needed in the blank (noun, adjective, adverb, verb) and context", "Only the number of letters", "The color of the ink", "Nothing before the blank"], "dap_an": 0, "giai": "Xác định đúng từ loại cần điền (danh/tính/trạng/động từ) và sắc thái nghĩa là bước cốt lõi của dạng từ loại."},
        {"hoi": "Kì 2 - If a blank comes right after a possessive adjective (my, his, their) and before a verb, what part of speech is usually needed?", "lua_chon": ["A noun or noun phrase", "A preposition", "A question mark", "An exclamation"], "dap_an": 0, "giai": "Sau tính từ sở hữu thường là danh từ (hoặc cụm danh từ)."},
        {"hoi": "Kì 2 - If a blank comes between \"be\" (is/are/was/were) and a main verb, or modifies a verb/adjective, what is often used?", "lua_chon": ["An adverb (often ending in -ly)", "A period", "A conjunction like 'but'", "A numeral"], "dap_an": 0, "giai": "Trạng từ thường bổ nghĩa cho động từ, tính từ hoặc đứng giữa trợ động từ/động từ tobe và động từ chính."},
        {"hoi": "Kì 2 - In sentence transformation, what does \"keep the meaning unchanged\" require?", "lua_chon": ["The rewritten sentence conveys the same core message using different grammar or vocabulary", "You change the facts of the original sentence", "You delete half of the information", "You write a completely new story"], "dap_an": 0, "giai": "Viết lại câu giữ nguyên nghĩa đòi hỏi diễn đạt đúng nội dung gốc bằng cấu trúc hoặc từ tương đương."},
        {"hoi": "Kì 2 - When practicing English for the Grade 10 entrance exam, reviewing vocabulary by topic (environment, technology, school life, culture...) helps you:", "lua_chon": ["remember related words and collocations together more effectively", "forget grammar rules", "avoid reading passages", "write shorter answers"], "dap_an": 0, "giai": "Học từ vựng theo chủ đề và cụm từ đi kèm (collocations) giúp nhớ lâu và áp dụng linh hoạt cho cả đọc hiểu lẫn viết."},
        {"hoi": "Kì 2 - What is a collocation in English?", "lua_chon": ["A natural combination of words that frequently go together (e.g., make a decision, pay attention)", "A spelling mistake", "A punctuation mark", "A silent letter"], "dap_an": 0, "giai": "'Collocation' là sự kết hợp từ tự nhiên, quen thuộc trong tiếng Anh (như 'make a decision', 'take notes')."},
        {"hoi": "Kì 2 - Which pair is a natural English collocation?", "lua_chon": ["make a mistake", "do a mistake", "make homework", "do a decision"], "dap_an": 0, "giai": "Trong tiếng Anh chuẩn dùng 'make a mistake' và 'do homework' / 'make a decision'."},
        {"hoi": "Kì 2 - Which pair is a natural English collocation?", "lua_chon": ["do homework", "make a shower", "do a photo", "make progress is wrong -> make progress"], "dap_an": 0, "giai": "'Do homework' và 'make progress' là các cụm từ cố định chuẩn xác."},
        {"hoi": "Kì 2 - When doing a cloze test (filling blanks in a short paragraph), reading the whole paragraph once first helps you:", "lua_chon": ["understand the general context and logical flow before choosing answers", "skip reading sentences around the blank", "ignore singular and plural forms", "finish in five seconds without thinking"], "dap_an": 0, "giai": "Đọc lướt toàn đoạn trước giúp nắm ngữ cảnh chung và mối liên kết ý giữa các câu."},
        {"hoi": "Kì 2 - After filling in all blanks of a cloze test or reading exercise, what should you do?", "lua_chon": ["Re-read the completed text to check grammar, meaning, and naturalness", "Erase your answers", "Ignore the remaining time", "Change every answer randomly"], "dap_an": 0, "giai": "Đọc lại toàn bộ đoạn sau khi điền giúp kiểm tra sự ăn khớp về ngữ pháp và ý nghĩa."},
        {"hoi": "Kì 2 - In English tests, what is the best way to handle tricky distractors in multiple-choice questions?", "lua_chon": ["Eliminate clearly wrong choices first and compare the remaining ones carefully", "Pick the longest option every time", "Pick the shortest option every time", "Never re-read the question"], "dap_an": 0, "giai": "Phương pháp loại trừ đáp án sai rõ ràng giúp tăng độ chính xác và tiết kiệm thời gian."},
        {"hoi": "Kì 2 - Consistent daily practice—even 20 to 30 minutes on grammar, vocabulary, and listening/reading—helps you:", "lua_chon": ["build steady progress and confidence for the Grade 10 entrance exam", "need no review at all", "forget previous lessons", "only study at the last minute"], "dap_an": 0, "giai": "Duy trì luyện tập đều đặn mỗi ngày giúp tích lũy kiến thức bền vững và giữ sự tự tin trước kì thi."}

    ]},
}

# ==============================================================
# 3. LUYỆN NGHE TIẾNG ANH (máy tính đọc bằng giọng tiếng Anh)
# ==============================================================
BAI_NGHE = [
    {"tieu_de": "A morning run in the park", "muc_do": "Dễ",
     "doan": "Every morning at six, Nam runs around the park near his house for thirty minutes. "
             "He listens to soft music while jogging and drinks a glass of warm water afterward. "
             "Running helps him stay energetic before going to school.",
     "cau": [
        {"hoi": "What time does Nam start running?", "lua_chon": ["5:00 am", "6:00 am", "7:00 am", "6:30 am"], "dap_an": 1},
        {"hoi": "How long does Nam run?", "lua_chon": ["15 minutes", "20 minutes", "30 minutes", "45 minutes"], "dap_an": 2},
        {"hoi": "What does Nam drink after running?", "lua_chon": ["Cold soda", "Warm water", "Iced coffee", "Orange juice"], "dap_an": 1},
     ]},
    {"tieu_de": "Cooking dinner with mom", "muc_do": "Dễ",
     "doan": "On Friday evening, Linh helps her mother cook dinner for the family. "
             "She washes the vegetables and sets the plates on the table. "
             "Tonight they are making fried rice, soup, and steamed fish.",
     "cau": [
        {"hoi": "When does Linh help her mother cook?", "lua_chon": ["Monday morning", "Friday evening", "Sunday noon", "Wednesday afternoon"], "dap_an": 1},
        {"hoi": "What does Linh do first?", "lua_chon": ["Washes the vegetables", "Cooks the fish", "Mops the floor", "Goes to the market"], "dap_an": 0},
        {"hoi": "Which dish is NOT mentioned for tonight?", "lua_chon": ["Fried rice", "Soup", "Steamed fish", "Roast chicken"], "dap_an": 3},
     ]},
    {"tieu_de": "Joining the English club", "muc_do": "Dễ",
     "doan": "The school English club meets every Wednesday afternoon in Room 204. "
             "Members play word games, watch short videos, and practice speaking in pairs. "
             "Anyone who wants to feel more confident speaking English is welcome.",
     "cau": [
        {"hoi": "When does the English club meet?", "lua_chon": ["Every Monday", "Every Wednesday", "Every Friday", "Every Saturday"], "dap_an": 1},
        {"hoi": "Where does the club meet?", "lua_chon": ["In the gym", "In Room 204", "In the library", "In the lab"], "dap_an": 1},
        {"hoi": "How do members practice speaking?", "lua_chon": ["In pairs", "Alone in silence", "By writing essays", "By singing"], "dap_an": 0},
     ]},
    {"tieu_de": "Preparing for a math test", "muc_do": "Dễ",
     "doan": "Kien has a math test on Thursday morning, so he reviews his notes every afternoon. "
             "He solves practice problems and asks his teacher when a question is difficult. "
             "He also packs his ruler, compass, and pens the night before.",
     "cau": [
        {"hoi": "When is Kien's math test?", "lua_chon": ["Tuesday", "Wednesday", "Thursday morning", "Friday afternoon"], "dap_an": 2},
        {"hoi": "What does Kien do when he meets a hard question?", "lua_chon": ["Skips it", "Asks his teacher", "Gives up", "Sleeps"], "dap_an": 1},
        {"hoi": "When does Kien pack his school bag?", "lua_chon": ["The night before", "On the bus", "During lunch", "Next week"], "dap_an": 0},
     ]},
    {"tieu_de": "A rainy afternoon at home", "muc_do": "Dễ",
     "doan": "It started raining heavily at two o'clock this afternoon, so Mai stayed indoors. "
             "She read a comic book, listened to the rain, and made hot tea for her father. "
             "By five o'clock, the rain stopped and the sky looked clear.",
     "cau": [
        {"hoi": "What time did the rain start?", "lua_chon": ["1:00 pm", "2:00 pm", "3:00 pm", "5:00 pm"], "dap_an": 1},
        {"hoi": "What did Mai make for her father?", "lua_chon": ["Hot tea", "Cold milk", "Lemonade", "Ice cream"], "dap_an": 0},
        {"hoi": "What happened at five o'clock?", "lua_chon": ["It snowed", "The rain stopped", "It got darker", "The wind blew hard"], "dap_an": 1},
     ]},
    {"tieu_de": "Visiting the science museum", "muc_do": "Dễ",
     "doan": "Last Sunday, Huy visited the city science museum with his cousin. "
             "They tried simple physics experiments and saw models of planets in the solar system. "
             "Huy bought a small notebook at the gift shop before going home.",
     "cau": [
        {"hoi": "Who did Huy visit the museum with?", "lua_chon": ["His cousin", "His coach", "His neighbor", "His boss"], "dap_an": 0},
        {"hoi": "What models did they see?", "lua_chon": ["Dinosaurs", "Planets in the solar system", "Ancient ships", "Trains"], "dap_an": 1},
        {"hoi": "What did Huy buy at the gift shop?", "lua_chon": ["A hat", "A small notebook", "A toy car", "A camera"], "dap_an": 1},
     ]},
    {"tieu_de": "Taking care of a pet dog", "muc_do": "Dễ",
     "doan": "Tuan has a brown puppy named Milo that is one year old. "
             "Tuan feeds Milo twice a day and takes him for a walk every evening. "
             "He also gives Milo a bath once a week to keep him clean and healthy.",
     "cau": [
        {"hoi": "How old is Milo?", "lua_chon": ["Six months", "One year", "Two years", "Five years"], "dap_an": 1},
        {"hoi": "How often does Tuan feed Milo?", "lua_chon": ["Once a day", "Twice a day", "Three times a day", "Once a week"], "dap_an": 1},
        {"hoi": "How often does Tuan give Milo a bath?", "lua_chon": ["Every day", "Once a week", "Once a month", "Never"], "dap_an": 1},
     ]},
    {"tieu_de": "Shopping at the local market", "muc_do": "Dễ",
     "doan": "Early on Saturday morning, Mrs. Lan goes to the local market to buy fresh food. "
             "She picks ripe bananas, green vegetables, and fresh fish from familiar sellers. "
             "She brings a cloth basket so she does not need plastic bags.",
     "cau": [
        {"hoi": "When does Mrs. Lan usually go to the market?", "lua_chon": ["Early Saturday morning", "Sunday night", "Monday noon", "Friday evening"], "dap_an": 0},
        {"hoi": "What fruit does she pick?", "lua_chon": ["Apples", "Ripe bananas", "Oranges", "Grapes"], "dap_an": 1},
        {"hoi": "Why does she bring a cloth basket?", "lua_chon": ["To carry books", "To avoid plastic bags", "To hold water", "To sit on"], "dap_an": 1},
     ]},
    {"tieu_de": "Playing badminton after school", "muc_do": "Dễ",
     "doan": "Every Tuesday and Friday, Phong and his friends play badminton in the school yard. "
             "They start at four thirty and play for about an hour. "
             "Phong says sport helps him relax after long hours of studying.",
     "cau": [
        {"hoi": "Which days does Phong play badminton?", "lua_chon": ["Monday and Wednesday", "Tuesday and Friday", "Thursday and Saturday", "Only Sunday"], "dap_an": 1},
        {"hoi": "What time do they start?", "lua_chon": ["3:30 pm", "4:00 pm", "4:30 pm", "5:30 pm"], "dap_an": 2},
        {"hoi": "How does Phong feel about playing sports?", "lua_chon": ["It makes him tired", "It helps him relax", "It is boring", "It wastes time"], "dap_an": 1},
     ]},
    {"tieu_de": "Getting ready for school", "muc_do": "Dễ",
     "doan": "Ngoc wakes up at six fifteen on school days and makes her bed right away. "
             "After brushing her teeth and putting on her uniform, she eats breakfast with her family. "
             "She leaves home at seven o'clock so she is never late.",
     "cau": [
        {"hoi": "What time does Ngoc wake up on school days?", "lua_chon": ["6:00 am", "6:15 am", "6:45 am", "7:00 am"], "dap_an": 1},
        {"hoi": "What does she do right after waking up?", "lua_chon": ["Watches TV", "Makes her bed", "Goes back to sleep", "Rides her bike"], "dap_an": 1},
        {"hoi": "Why does she leave home at seven o'clock?", "lua_chon": ["To buy lunch", "To avoid being late", "To meet friends", "To walk her dog"], "dap_an": 1},
     ]},
    {"tieu_de": "Learning to ride a bicycle", "muc_do": "Dễ",
     "doan": "When An first learned to ride a bicycle, he was afraid of falling down. "
             "His father held the back of the seat and encouraged him in the empty schoolyard. "
             "After three days of practice, An could ride on his own.",
     "cau": [
        {"hoi": "What was An afraid of at first?", "lua_chon": ["Dogs", "Falling down", "Loud noises", "Darkness"], "dap_an": 1},
        {"hoi": "Where did they practice?", "lua_chon": ["On a busy highway", "In an empty schoolyard", "Inside a mall", "On a beach"], "dap_an": 1},
        {"hoi": "How long did it take An to ride on his own?", "lua_chon": ["One hour", "Three days", "Two weeks", "One month"], "dap_an": 1},
     ]},
    {"tieu_de": "A birthday surprise party", "muc_do": "Dễ",
     "doan": "Yesterday was Bao's fifteenth birthday, and his friends planned a surprise party at his house. "
             "They decorated the room with balloons and brought a chocolate cake. "
             "Bao felt very happy and thanked everyone for coming.",
     "cau": [
        {"hoi": "How old did Bao turn yesterday?", "lua_chon": ["13", "14", "15", "16"], "dap_an": 2},
        {"hoi": "What kind of cake did his friends bring?", "lua_chon": ["Strawberry cake", "Chocolate cake", "Coconut cake", "Mango cake"], "dap_an": 1},
        {"hoi": "How did Bao feel?", "lua_chon": ["Angry", "Very happy", "Sleepy", "Bored"], "dap_an": 1},
     ]},
    {"tieu_de": "Celebrating Tet at home", "muc_do": "Trung bình",
     "doan": "Before Tet, families clean their houses and buy peach blossoms or kumquat trees to decorate. "
             "On the first day of the Lunar New Year, children wear new clothes and wish grandparents good health. "
             "In return, elders often give children lucky money in red envelopes.",
     "cau": [
        {"hoi": "What do families often buy to decorate before Tet?", "lua_chon": ["Pine trees", "Peach blossoms or kumquat trees", "Roses", "Cactuses"], "dap_an": 1},
        {"hoi": "What do children wish their grandparents on the first day?", "lua_chon": ["Good luck in exams", "Good health", "A safe trip", "Success in business"], "dap_an": 1},
        {"hoi": "What are lucky money envelopes usually colored?", "lua_chon": ["Blue", "Yellow", "Red", "Green"], "dap_an": 2},
     ]},
    {"tieu_de": "Benefits of reading books", "muc_do": "Trung bình",
     "doan": "Reading books regularly helps students expand their vocabulary and understand different cultures. "
             "Unlike watching fast videos, reading requires focus and builds stronger imagination. "
             "Even twenty minutes of reading before sleep can calm the mind.",
     "cau": [
        {"hoi": "What is one benefit of reading books mentioned?", "lua_chon": ["Expanding vocabulary", "Running faster", "Sleeping all day", "Using less paper"], "dap_an": 0},
        {"hoi": "What does reading build that fast videos do less of?", "lua_chon": ["Stronger imagination", "Louder voices", "Brighter screens", "Faster typing"], "dap_an": 0},
        {"hoi": "How much time before sleep is mentioned?", "lua_chon": ["Five minutes", "Twenty minutes", "Two hours", "One hour"], "dap_an": 1},
     ]},
    {"tieu_de": "A school field trip to a craft village", "muc_do": "Trung bình",
     "doan": "Last month, Grade 9 students went on a field trip to a traditional pottery village. "
             "An experienced artisan showed them how to shape clay on a spinning wheel. "
             "Each student made a small cup to bring home as a souvenir.",
     "cau": [
        {"hoi": "What kind of village did the students visit?", "lua_chon": ["A fishing village", "A pottery village", "A silk village", "A tea village"], "dap_an": 1},
        {"hoi": "What did the artisan show them how to shape?", "lua_chon": ["Wood", "Clay", "Glass", "Metal"], "dap_an": 1},
        {"hoi": "What did each student make to take home?", "lua_chon": ["A hat", "A small cup", "A picture", "A basket"], "dap_an": 1},
     ]},
    {"tieu_de": "Online learning versus classroom learning", "muc_do": "Trung bình",
     "doan": "Online classes save travel time and allow students to review recorded lessons easily. "
             "However, studying in a real classroom makes it easier to discuss ideas with friends and teachers. "
             "Many students find that combining both ways works best.",
     "cau": [
        {"hoi": "What is an advantage of online classes mentioned?", "lua_chon": ["Free lunch", "Saving travel time", "No homework", "Longer holidays"], "dap_an": 1},
        {"hoi": "What is easier in a real classroom?", "lua_chon": ["Wearing pajamas", "Discussing ideas with friends and teachers", "Skipping lessons", "Using no books"], "dap_an": 1},
        {"hoi": "What do many students think works best?", "lua_chon": ["Only online learning", "Only classroom learning", "Combining both ways", "Not studying"], "dap_an": 2},
     ]},
    {"tieu_de": "Saving electricity at home", "muc_do": "Trung bình",
     "doan": "Using too much electricity increases monthly bills and puts pressure on power plants. "
             "We can save energy by turning off lights and fans when leaving a room. "
             "Setting air conditioners to twenty-six degrees Celsius is also a smart habit.",
     "cau": [
        {"hoi": "What happens when we use too much electricity?", "lua_chon": ["Bills get lower", "Monthly bills increase", "Air gets cleaner", "Rooms get cooler"], "dap_an": 1},
        {"hoi": "What should we do when leaving a room?", "lua_chon": ["Turn on all TVs", "Turn off lights and fans", "Open the fridge", "Close the windows only"], "dap_an": 1},
        {"hoi": "What air conditioner temperature is suggested?", "lua_chon": ["18°C", "20°C", "26°C", "30°C"], "dap_an": 2},
     ]},
    {"tieu_de": "Choosing a part-time summer job", "muc_do": "Trung bình",
     "doan": "During summer vacation, some teenagers take part-time jobs to earn pocket money and gain experience. "
             "Working at a bookstore or cafe teaches communication skills and responsibility. "
             "Experts advise teens to choose safe hours and balance work with rest.",
     "cau": [
        {"hoi": "Why do some teenagers take part-time summer jobs?", "lua_chon": ["To earn pocket money and gain experience", "To skip school", "To buy a house", "To travel abroad"], "dap_an": 0},
        {"hoi": "Which skill can working at a cafe teach?", "lua_chon": ["Surgery", "Communication skills", "Architecture", "Pilot skills"], "dap_an": 1},
        {"hoi": "What do experts advise teenagers to do?", "lua_chon": ["Work all night", "Choose safe hours and balance rest", "Quit studying", "Spend all money at once"], "dap_an": 1},
     ]},
    {"tieu_de": "Healthy eating for teenagers", "muc_do": "Trung bình",
     "doan": "Growing teenagers need balanced meals with protein, vitamins, and whole grains. "
             "Drinking enough water and eating fresh fruit help keep energy steady during the day. "
             "Too much fast food and sugary drinks can make you feel tired and gain weight.",
     "cau": [
        {"hoi": "What do teenagers need for balanced meals?", "lua_chon": ["Only candy", "Protein, vitamins, and whole grains", "Only fried food", "Only soda"], "dap_an": 1},
        {"hoi": "What helps keep energy steady during the day?", "lua_chon": ["Drinking enough water and eating fruit", "Skipping breakfast", "Drinking energy drinks", "Eating chips only"], "dap_an": 0},
        {"hoi": "What can too much fast food cause?", "lua_chon": ["Feeling tired and gaining weight", "Better eyesight", "Stronger teeth", "Faster height growth"], "dap_an": 0},
     ]},
    {"tieu_de": "A visit to Hoi An ancient town", "muc_do": "Trung bình",
     "doan": "Hoi An is famous for its yellow walls, wooden houses, and colorful lanterns at night. "
             "Visitors enjoy walking along the Hoai River and tasting local dishes like cao lau. "
             "Because the old quarter is quiet and car-free at certain hours, walking is pleasant.",
     "cau": [
        {"hoi": "What is Hoi An famous for at night?", "lua_chon": ["Snow", "Colorful lanterns", "Skyscrapers", "Subways"], "dap_an": 1},
        {"hoi": "Which local dish is mentioned?", "lua_chon": ["Pho", "Cao lau", "Pizza", "Sushi"], "dap_an": 1},
        {"hoi": "Why is walking in the old quarter pleasant?", "lua_chon": ["It is noisy", "It is quiet and car-free at certain hours", "It has no trees", "It is always hot"], "dap_an": 1},
     ]},
    {"tieu_de": "Volunteering at a local shelter", "muc_do": "Trung bình",
     "doan": "Every month, a group of students volunteers at a shelter for elderly people. "
             "They help clean the garden, read newspapers aloud, and chat with the residents. "
             "The students say helping others brings them joy and gratitude.",
     "cau": [
        {"hoi": "How often do the students volunteer at the shelter?", "lua_chon": ["Every day", "Every month", "Once a year", "Never"], "dap_an": 1},
        {"hoi": "What do the students do with the residents?", "lua_chon": ["Read newspapers and chat", "Play video games", "Build houses", "Sell tickets"], "dap_an": 0},
        {"hoi": "How does volunteering make the students feel?", "lua_chon": ["Joy and gratitude", "Bored and angry", "Lonely", "Afraid"], "dap_an": 0},
     ]},
    {"tieu_de": "Managing exam stress", "muc_do": "Trung bình",
     "doan": "Feeling nervous before big exams is normal, but too much stress can hurt your memory. "
             "Taking deep breaths, stretching for five minutes, and talking to parents can help. "
             "Studying a little bit each day is much better than staying up all night.",
     "cau": [
        {"hoi": "What can too much stress hurt?", "lua_chon": ["Your memory", "Your shoes", "Your bicycle", "Your notebook"], "dap_an": 0},
        {"hoi": "Which activity is suggested to calm down?", "lua_chon": ["Taking deep breaths", "Drinking five coffees", "Yelling", "Skipping meals"], "dap_an": 0},
        {"hoi": "What is better than staying up all night?", "lua_chon": ["Studying a little bit each day", "Not sleeping for three days", "Watching TV till 3 am", "Forgetting the test"], "dap_an": 0},
     ]},
    {"tieu_de": "How a school garden works", "muc_do": "Trung bình",
     "doan": "Behind the science building, students grow herbs, lettuce, and tomatoes in raised beds. "
             "They water the plants in the morning and use compost made from fallen leaves. "
             "The harvested vegetables are shared with the school kitchen.",
     "cau": [
        {"hoi": "Where is the school garden located?", "lua_chon": ["Behind the science building", "On the roof", "Inside the library", "Near the bus stop"], "dap_an": 0},
        {"hoi": "What do students use as compost?", "lua_chon": ["Fallen leaves", "Plastic bottles", "Sand", "Paint"], "dap_an": 0},
        {"hoi": "Where do the harvested vegetables go?", "lua_chon": ["To the school kitchen", "To a supermarket", "To a factory", "Into the trash"], "dap_an": 0},
     ]},
    {"tieu_de": "Safety rules for riding e-bikes", "muc_do": "Trung bình",
     "doan": "Electric bicycles are convenient for students, yet accidents happen when riders are careless. "
             "Riders must always wear a properly fastened helmet and obey traffic lights. "
             "Using a phone while riding is dangerous and should be avoided.",
     "cau": [
        {"hoi": "What must riders always wear?", "lua_chon": ["A properly fastened helmet", "Sunglasses", "A heavy coat", "Gloves only"], "dap_an": 0},
        {"hoi": "What should riders avoid while riding?", "lua_chon": ["Looking ahead", "Using a phone", "Slowing at crossings", "Checking mirrors"], "dap_an": 1},
        {"hoi": "Why do accidents happen on e-bikes?", "lua_chon": ["When riders are careless", "When bikes are new", "When roads are wide", "When weather is sunny"], "dap_an": 0},
     ]},
    {"tieu_de": "The history of paper and books", "muc_do": "Khó",
     "doan": "Before paper was invented in ancient China, people wrote on bamboo strips, silk, or clay tablets. "
             "The invention of paper made writing much lighter and easier to store. "
             "Later, printing presses allowed books to be copied quickly and shared with more people.",
     "cau": [
        {"hoi": "What did people write on before paper was invented?", "lua_chon": ["Plastic cards", "Bamboo strips, silk, or clay tablets", "Glass screens", "Aluminum foil"], "dap_an": 1},
        {"hoi": "How did paper improve on earlier materials?", "lua_chon": ["It was heavier", "It was lighter and easier to store", "It could not hold ink", "It lasted forever in water"], "dap_an": 1},
        {"hoi": "What did printing presses help do?", "lua_chon": ["Copy books quickly for more people", "Replace all libraries", "Stop people from reading", "Make books invisible"], "dap_an": 0},
     ]},
    {"tieu_de": "Renewable energy sources", "muc_do": "Khó",
     "doan": "Unlike coal and oil, solar and wind energy do not run out and produce far less pollution. "
             "Solar panels convert sunlight into electricity, while wind turbines use air movement to generate power. "
             "However, weather changes can affect how steadily they produce energy.",
     "cau": [
        {"hoi": "Which energy sources are mentioned as renewable?", "lua_chon": ["Coal and oil", "Solar and wind energy", "Natural gas and diesel", "Wood and charcoal"], "dap_an": 1},
        {"hoi": "What do solar panels convert into electricity?", "lua_chon": ["Rainwater", "Sunlight", "Soil", "Sound"], "dap_an": 1},
        {"hoi": "What is one limitation mentioned?", "lua_chon": ["They are too heavy", "Weather changes can affect steady output", "They never work during the day", "They produce toxic smoke"], "dap_an": 1},
     ]},
    {"tieu_de": "Digital footprints and privacy", "muc_do": "Khó",
     "doan": "Every photo, comment, or search you make online leaves a digital footprint that can last for years. "
             "Sharing personal details like your home address or school schedule can put you at risk. "
             "Think carefully before posting and check privacy settings on your accounts.",
     "cau": [
        {"hoi": "What is a digital footprint?", "lua_chon": ["A mark left on a beach", "The record of your online activity", "A computer virus", "A new type of shoe"], "dap_an": 1},
        {"hoi": "Which detail is risky to share publicly?", "lua_chon": ["Your favorite color", "Your home address or school schedule", "A book title", "A weather report"], "dap_an": 1},
        {"hoi": "What is recommended before posting online?", "lua_chon": ["Think carefully and check privacy settings", "Share your password", "Post everything quickly", "Ignore safety rules"], "dap_an": 0},
     ]},
    {"tieu_de": "Preserving traditional crafts", "muc_do": "Khó",
     "doan": "Many traditional crafts face challenges as cheaper factory-made goods become common. "
             "To keep these skills alive, artisans are combining classic designs with modern practical uses. "
             "Tourism and workshops also help young people appreciate handmade products.",
     "cau": [
        {"hoi": "What challenge do many traditional crafts face?", "lua_chon": ["Lack of customers in winter", "Competition from cheaper factory goods", "Too many artisans", "No raw materials"], "dap_an": 1},
        {"hoi": "How are artisans keeping skills alive?", "lua_chon": ["By stopping production", "By combining classic designs with modern uses", "By hiding their work", "By raising prices ten times"], "dap_an": 1},
        {"hoi": "What helps young people appreciate handmade items?", "lua_chon": ["Tourism and workshops", "Television commercials only", "Closing museums", "Ignoring history"], "dap_an": 0},
     ]},
    {"tieu_de": "Why sleep matters for learning", "muc_do": "Khó",
     "doan": "During deep sleep, the brain organizes new information learned during the day and strengthens memory. "
             "Students who sleep too little often find it hard to concentrate and solve problems. "
             "Keeping a regular sleep schedule helps improve both mood and test performance.",
     "cau": [
        {"hoi": "What does the brain do during sleep according to the passage?", "lua_chon": ["Deletes all memories", "Organizes new information and strengthens memory", "Stops working completely", "Creates new languages"], "dap_an": 1},
        {"hoi": "What happens when students sleep too little?", "lua_chon": ["Concentration and problem-solving get harder", "They grow taller instantly", "They never feel tired", "They finish tests faster"], "dap_an": 0},
        {"hoi": "What does a regular sleep schedule improve?", "lua_chon": ["Both mood and test performance", "Only running speed", "Only drawing skills", "Nothing at all"], "dap_an": 0},
     ]},
    {"tieu_de": "Urban green spaces and health", "muc_do": "Khó",
     "doan": "Parks and tree-lined streets cool down hot city air during summer months. "
             "They also give residents places to exercise, meet neighbors, and recover from mental fatigue. "
             "City planners are trying to protect existing green areas as neighborhoods grow.",
     "cau": [
        {"hoi": "How do parks and trees affect city air in summer?", "lua_chon": ["They cool it down", "They make it drier", "They make it louder", "They block all wind"], "dap_an": 0},
        {"hoi": "What can residents do in green spaces?", "lua_chon": ["Exercise and recover from mental fatigue", "Drive trucks", "Build factories", "Mine coal"], "dap_an": 0},
        {"hoi": "What are city planners trying to do?", "lua_chon": ["Cut down all trees", "Protect existing green areas", "Close every park", "Remove sidewalks"], "dap_an": 1},
     ]},
    {"tieu_de": "Water conservation in agriculture", "muc_do": "Khó",
     "doan": "Farming uses a large share of fresh water, especially in regions with dry seasons. "
             "Drip irrigation delivers water directly to plant roots, reducing waste from evaporation. "
             "Choosing drought-tolerant crops also helps farmers protect harvests when rainfall is low.",
     "cau": [
        {"hoi": "Why is water conservation crucial in dry farming regions?", "lua_chon": ["Farming uses much fresh water", "Rain never falls anywhere", "Plants do not need water", "Rivers are too full"], "dap_an": 0},
        {"hoi": "How does drip irrigation save water?", "lua_chon": ["It sprays water into the air", "It delivers water directly to plant roots", "It floods the whole field", "It boils the water"], "dap_an": 1},
        {"hoi": "What helps farmers when rainfall is low?", "lua_chon": ["Drought-tolerant crops", "Planting only in deserts", "Stopping all irrigation", "Removing soil"], "dap_an": 0},
     ]},
    {"tieu_de": "Effective teamwork in group projects", "muc_do": "Khó",
     "doan": "Successful group projects depend on clear roles, honest communication, and respect for deadlines. "
             "When members listen actively instead of interrupting, groups solve problems faster. "
             "Reviewing progress together early prevents last-minute rushing before a presentation.",
     "cau": [
        {"hoi": "What do successful group projects depend on?", "lua_chon": ["Clear roles and honest communication", "One person doing everything", "Working in secret", "Ignoring deadlines"], "dap_an": 0},
        {"hoi": "What happens when members listen actively?", "lua_chon": ["Groups solve problems faster", "Arguments increase", "Work stops", "Notes disappear"], "dap_an": 0},
        {"hoi": "How can teams avoid last-minute rushing?", "lua_chon": ["By reviewing progress together early", "By starting the night before", "By skipping practice", "By changing topics daily"], "dap_an": 0},
     ]},
    {"tieu_de": "Changes in family communication", "muc_do": "Khó",
     "doan": "Messaging apps make it easy to stay in touch with relatives who live far away. "
             "However, quick text messages can sometimes be misunderstood if tone is unclear. "
             "Many families still set aside dinner time to talk face to face without phones.",
     "cau": [
        {"hoi": "How do messaging apps help families?", "lua_chon": ["They keep relatives far away in touch", "They replace all meals", "They make travel free", "They stop phone calls"], "dap_an": 0},
        {"hoi": "Why can text messages sometimes be misunderstood?", "lua_chon": ["Tone can be unclear", "Texts are too long", "Phones have no screens", "Words disappear"], "dap_an": 0},
        {"hoi": "How do many families talk face to face?", "lua_chon": ["During dinner time without phones", "While driving fast", "In noisy cinemas", "Only on holidays"], "dap_an": 0},
     ]},
    {"tieu_de": "Career choices in a changing world", "muc_do": "Khó",
     "doan": "New technologies are changing many jobs, while skills like critical thinking and adaptability remain essential. "
             "Students do not need to decide their entire life today, but exploring interests is helpful. "
             "Learning how to learn new tools will stay valuable throughout adulthood.",
     "cau": [
        {"hoi": "Which skills remain essential as jobs change?", "lua_chon": ["Critical thinking and adaptability", "Typing speed only", "Memorizing phone numbers", "Avoiding new ideas"], "dap_an": 0},
        {"hoi": "What is helpful for students right now?", "lua_chon": ["Exploring their interests", "Retiring early", "Ignoring school subjects", "Choosing one job forever at age 10"], "dap_an": 0},
        {"hoi": "What skill stays valuable in adulthood?", "lua_chon": ["Learning how to learn new tools", "Never reading again", "Working without breaks", "Refusing teamwork"], "dap_an": 0},
     ]},
    {"tieu_de": "The role of libraries in the digital age", "muc_do": "Khó",
     "doan": "Even though information is available online, modern libraries remain valuable community spaces. "
             "They offer quiet study areas, reliable reference books, and free digital resources. "
             "Librarians can also guide students in finding trustworthy sources for research.",
     "cau": [
        {"hoi": "Why are libraries still valuable today?", "lua_chon": ["They offer quiet study spaces and reliable resources", "They have no books left", "They ban computers", "They are open only 1 hour"], "dap_an": 0},
        {"hoi": "How can librarians help students?", "lua_chon": ["By guiding them to trustworthy sources", "By taking exams for them", "By writing their essays", "By selling snacks"], "dap_an": 0},
        {"hoi": "What do modern libraries provide besides printed books?", "lua_chon": ["Free digital resources", "Movie theaters", "Swimming pools", "Parking garages"], "dap_an": 0},
     ]},
    {"tieu_de": "Protecting coral reefs", "muc_do": "Khó",
     "doan": "Coral reefs support thousands of marine species and help protect coastlines from strong waves. "
             "Warming ocean water and pollution threaten these fragile ecosystems around the world. "
             "Reducing carbon emissions and avoiding anchor damage help reefs recover.",
     "cau": [
        {"hoi": "How do coral reefs help coastlines?", "lua_chon": ["By protecting them from strong waves", "By heating the sand", "By stopping tides", "By creating deserts"], "dap_an": 0},
        {"hoi": "What threatens coral reefs?", "lua_chon": ["Warming ocean water and pollution", "Cold breezes", "Small fish", "Clean currents"], "dap_an": 0},
        {"hoi": "Which action helps protect coral reefs?", "lua_chon": ["Reducing carbon emissions", "Dumping trash", "Dropping heavy anchors on coral", "Polluting rivers"], "dap_an": 0},
     ]},
    {"tieu_de": "Preparing a short presentation", "muc_do": "Trung bình",
     "doan": "A good school presentation starts with a clear main idea and two or three supporting points. "
             "Speakers should use simple slides with short keywords instead of reading long paragraphs. "
             "Practicing out loud once or twice helps you speak smoothly and check your time.",
     "cau": [
        {"hoi": "What should a good presentation start with?", "lua_chon": ["A clear main idea", "A long apology", "Random jokes only", "Closing the slides"], "dap_an": 0},
        {"hoi": "What is better on slides than long paragraphs?", "lua_chon": ["Short keywords", "Tiny unreadable text", "Blank pages only", "Full essays"], "dap_an": 0},
        {"hoi": "Why should you practice out loud beforehand?", "lua_chon": ["To speak smoothly and check timing", "To lose your voice", "To memorize nothing", "To skip the audience"], "dap_an": 0},
     ]},
    {"tieu_de": "Cycling to school safely", "muc_do": "Dễ",
     "doan": "Minh rides his bicycle to school every morning and checks his brakes before leaving. "
             "He rides in the bike lane, signals before turning, and wears bright colors on cloudy days. "
             "Following traffic rules keeps him safe on busy streets.",
     "cau": [
        {"hoi": "What does Minh check before leaving home?", "lua_chon": ["His brakes", "His television", "His passport", "His umbrella"], "dap_an": 0},
        {"hoi": "What does he do before turning?", "lua_chon": ["Signals", "Closes his eyes", "Stops in the middle", "Rings a bell nonstop"], "dap_an": 0},
        {"hoi": "What does he wear on cloudy days?", "lua_chon": ["Bright colors", "Dark sunglasses", "Heavy boots", "A party hat"], "dap_an": 0},
     ]},
    {"tieu_de": "A weekend trip to the mountains", "muc_do": "Trung bình",
     "doan": "Last weekend, Thu and her family drove to a cool mountain town for two days. "
             "They walked through pine forests in the morning and enjoyed grilled corn by the night market. "
             "Thu brought a warm jacket because evenings in the mountains were chilly.",
     "cau": [
        {"hoi": "How long was Thu's mountain trip?", "lua_chon": ["One day", "Two days", "Five days", "Two weeks"], "dap_an": 1},
        {"hoi": "What did they eat at the night market?", "lua_chon": ["Grilled corn", "Fried noodles", "Ice cream cake", "Sushi rolls"], "dap_an": 0},
        {"hoi": "Why did Thu need a warm jacket?", "lua_chon": ["Mountain evenings were chilly", "It was midsummer noon", "She went swimming", "Her shirt was wet"], "dap_an": 0},
     ]},
    {"tieu_de": "Organizing a study desk", "muc_do": "Dễ",
     "doan": "A tidy study desk makes it easier to find pens, notebooks, and textbooks quickly. "
             "Khoa keeps only the books he needs for today's lessons on top of his desk. "
             "He puts his phone in another room so he is not distracted while studying.",
     "cau": [
        {"hoi": "Why does Khoa like a tidy desk?", "lua_chon": ["To find study items quickly", "To have more room for toys", "To hide his homework", "To sleep on it"], "dap_an": 0},
        {"hoi": "Which books does Khoa keep on top of his desk?", "lua_chon": ["Books for today's lessons", "All books from Grade 1", "Storybooks only", "No books"], "dap_an": 0},
        {"hoi": "Where does Khoa put his phone while studying?", "lua_chon": ["In another room", "Right next to his keyboard", "Inside his lunchbox", "Under his pillow"], "dap_an": 0},
     ]},
    {"tieu_de": "Recycling at school", "muc_do": "Trung bình",
     "doan": "Our school has separate bins for paper, plastic bottles, and general waste in every hallway. "
             "Students rinse empty drink bottles before putting them in the recycling bin. "
             "At the end of each month, collected materials are sent to a recycling center.",
     "cau": [
        {"hoi": "Where are the separate bins placed?", "lua_chon": ["In every hallway", "On the sports field", "In the principal's office", "At the bus stop"], "dap_an": 0},
        {"hoi": "What do students do before recycling drink bottles?", "lua_chon": ["Rinse them", "Crush them with hammers", "Paint them black", "Fill them with sand"], "dap_an": 0},
        {"hoi": "When are collected materials sent to the recycling center?", "lua_chon": ["At the end of each month", "Every hour", "Once every five years", "Never"], "dap_an": 0},
     ]},
    {"tieu_de": "Learning a musical instrument", "muc_do": "Trung bình",
     "doan": "Learning to play the guitar takes patience and twenty minutes of practice almost every day. "
             "At first, Trang's fingers hurt and chords sounded slow, but she did not quit. "
             "After three months, she could play several simple songs for her family.",
     "cau": [
        {"hoi": "How long does Trang usually practice each time?", "lua_chon": ["About twenty minutes", "Three hours", "Five minutes", "Once a month"], "dap_an": 0},
        {"hoi": "What was hard for Trang at the beginning?", "lua_chon": ["Finger pain and slow chords", "Buying strings", "Reading large print", "Sitting on a chair"], "dap_an": 0},
        {"hoi": "What could Trang do after three months?", "lua_chon": ["Play several simple songs", "Perform in a stadium", "Write a symphony", "Teach a university class"], "dap_an": 0},
     ]},
    {"tieu_de": "Planning a healthy picnic", "muc_do": "Dễ",
     "doan": "For Sunday's picnic in the park, the group packed sandwiches, fruit salad, and water. "
             "They brought a large mat to sit on and a trash bag to clean up afterward. "
             "They also packed a ball to play light games together.",
     "cau": [
        {"hoi": "Where is the picnic taking place?", "lua_chon": ["In the park", "At a cinema", "In a classroom", "At an airport"], "dap_an": 0},
        {"hoi": "What did they bring to clean up afterward?", "lua_chon": ["A trash bag", "A vacuum cleaner", "A broom", "Soap only"], "dap_an": 0},
        {"hoi": "What did they pack for games?", "lua_chon": ["A ball", "Board games", "Video consoles", "Roller skates"], "dap_an": 0},
     ]},
    {"tieu_de": "Visiting a grandparent's farm", "muc_do": "Trung bình",
     "doan": "On her grandfather's small farm, Ha saw chickens, ducks, and rows of fruit trees. "
             "In the late afternoon, the air smelled fresh after watering the garden. "
             "Ha learned how much care it takes to grow healthy food.",
     "cau": [
        {"hoi": "Which animals are mentioned on the farm?", "lua_chon": ["Chickens and ducks", "Lions and tigers", "Horses and sheep", "Camels and goats"], "dap_an": 0},
        {"hoi": "When did the air smell fresh?", "lua_chon": ["In the late afternoon after watering", "At midnight", "During a sandstorm", "Before sunrise only"], "dap_an": 0},
        {"hoi": "What did Ha learn from the visit?", "lua_chon": ["How much care growing healthy food takes", "How to drive a tractor fast", "How to build a dam", "How to repair phones"], "dap_an": 0},
     ]},
    {"tieu_de": "Building good morning routines", "muc_do": "Trung bình",
     "doan": "A calm morning routine sets a positive tone for the rest of the day. "
             "Opening the curtains for natural light and eating a good breakfast help wake up the body. "
             "Checking your to-do list early makes it easier to focus on top priorities.",
     "cau": [
        {"hoi": "What helps wake up the body in the morning?", "lua_chon": ["Natural light and a good breakfast", "Skipping meals", "Staying in a dark room", "Drinking nothing all day"], "dap_an": 0},
        {"hoi": "What makes focusing on priorities easier?", "lua_chon": ["Checking a to-do list early", "Ignoring all plans", "Sleeping until noon", "Watching TV while eating"], "dap_an": 0},
        {"hoi": "What does a calm morning routine help create?", "lua_chon": ["A positive tone for the day", "Extra homework", "Loud noise", "Traffic jams"], "dap_an": 0},
     ]},
]

NGHE_CHEP = [
    # --- Cấp độ Dễ (15 câu) ---
    "I usually get up at six o'clock in the morning.",
    "My favourite subject at school is English.",
    "We should save water and electricity at home.",
    "She has lived in Hanoi since two thousand twenty.",
    "If it rains tomorrow, we will stay at home.",
    "The Internet helps us learn many new things every day.",
    "Practice makes perfect when learning a foreign language.",
    "Please turn off the lights before you leave the room.",
    "Reading books every day helps improve your vocabulary.",
    "We should plant more trees to keep the air clean.",
    "He asked me where I lived and what I was doing.",
    "The harder you study now, the more confident you will feel.",
    "They are going to visit their grandparents this weekend.",
    "Don't forget to wash your hands before meals.",
    "My mother usually cooks dinner for the whole family.",

    # --- Cấp độ Trung bình (20 câu) ---
    "Smartphones are useful, but we should not spend too much time on screens.",
    "Taking a ten-minute break helps rest your eyes during study hours.",
    "Wearing a helmet while riding an electric bike is essential for safety.",
    "Our school library opens from seven thirty in the morning.",
    "Recycling plastic bottles helps protect marine life in the ocean.",
    "Many teenagers enjoy playing badminton in the school yard after class.",
    "Walking along the beach in the early morning is very refreshing.",
    "She suggested putting garbage bins in all public parks.",
    "If I were you, I would practice speaking English more often.",
    "Although the bus was crowded, he managed to find a seat.",
    "The book which I borrowed from the library yesterday is fascinating.",
    "Tet is the most important traditional festival for Vietnamese people.",
    "Setting a daily timetable makes it easier to achieve your goals.",
    "Eating balanced meals with fresh fruit keeps your body energetic.",
    "He wishes he could communicate fluently with foreign tourists.",
    "You ought to review all grammar rules before taking the final exam.",
    "Volunteering at a local shelter brings joy and valuable experience.",
    "Using public transport reduces traffic congestion during rush hours.",
    "Solar power is a renewable energy source that produces less pollution.",
    "Good time management skills can significantly reduce exam stress.",

    # --- Cấp độ Nâng cao (15 câu) ---
    "Traditional craft villages combine classic designs with modern practical uses.",
    "Deep sleep allows the brain to organize new information and strengthen memory.",
    "Every comment or photo you post online leaves a lasting digital footprint.",
    "Urban green spaces play a vital role in cooling down hot summer air.",
    "Effective teamwork depends on clear roles, active listening, and mutual respect.",
    "Drip irrigation delivers water directly to plant roots to minimize waste.",
    "Developing critical thinking abilities is essential in an ever-changing world.",
    "Librarians can guide students toward finding reliable sources for research.",
    "Coral reefs shield coastlines from erosion caused by powerful ocean waves.",
    "Delivering a clear presentation requires concise key words rather than long texts.",
    "Establishing a calm morning routine sets a positive tone for the entire day.",
    "Traditional festivals help preserve cultural heritage for future generations.",
    "Reducing carbon emissions is a crucial step in combating global climate change.",
    "Learning to play a musical instrument demands continuous practice and patience.",
    "Digital platforms offer flexible opportunities for self-study and skill growth.",
]

# ==============================================================
# 4. LUYỆN NÓI TIẾNG ANH (nhận diện giọng nói của bạn)
# ==============================================================
BAI_NOI = {
    "Từ vựng": ["environment", "technology", "comfortable", "vegetable", "temperature",
                "education", "volunteer", "pollution", "celebrate", "traditional",
                "pronunciation", "responsibility", "sustainable", "achievement", "opportunity",
                "communication", "independent", "conservation", "motivation", "determination",
                "adaptability", "agriculture", "application", "architecture", "atmosphere",
                "biodiversity", "celebration", "characteristic", "collaboration", "community",
                "competition", "confidence", "consequence", "convenience", "cooperation",
                "creativity", "curiosity", "deforestation", "destination", "development",
                "discipline", "diversity", "electricity", "encouragement", "enthusiasm",
                "experiment", "explanation", "exploration", "facility", "generation",
                "globalization", "heritage", "imagination", "improvement", "infrastructure",
                "innovation", "inspiration", "instruction", "literature", "management",
                "navigation", "observation", "relationship", "friendship", "neighbor",
                "neighborhood", "household", "chore", "routine", "habit",
                "lifestyle", "balanced", "healthy", "nutrition", "ingredient",
                "recipe", "delicious", "refreshing", "energetic", "relaxation",
                "entertainment", "hobby", "leisure", "activity", "outdoor",
                "indoor", "schedule", "timetable", "deadline", "punctual",
                "polite", "generous", "kindness", "patience", "honesty",
                "respect", "sympathy", "empathy", "gratitude", "happiness",
                "emotion", "feeling", "classroom", "homework", "assignment",
                "project", "presentation", "vocabulary", "grammar", "fluency",
                "comprehension", "knowledge", "subject", "history", "geography",
                "mathematics", "physics", "chemistry", "biology", "science",
                "research", "discovery", "solution", "strategy", "concentrate",
                "concentration", "memorize", "review", "practice", "progress",
                "performance", "examination", "qualification", "scholarship", "graduation",
                "curriculum", "laboratory", "journey", "traveler", "sightseeing",
                "scenery", "landscape", "mountain", "valley", "coastline",
                "island", "ocean", "climate", "weather", "forecast",
                "season", "monsoon", "transport", "transportation", "vehicle",
                "passenger", "commuter", "traffic", "congestion", "pavement",
                "sidewalk", "intersection", "suburb", "urban", "rural",
                "countryside", "monument", "museum", "festival", "custom",
                "culture", "cultural", "ecosystem", "habitat", "wildlife",
                "species", "endangered", "protect", "protection", "recycle",
                "recycling", "waste", "garbage", "plastic", "emission",
                "carbon", "renewable", "solar", "energy", "resource",
                "natural", "preserve", "preservation", "flood", "drought",
                "storm", "earthquake", "internet", "website", "software",
                "hardware", "digital", "device", "smartphone", "screen",
                "information", "message", "media", "network", "security",
                "privacy", "safety", "accident", "injury", "medicine",
                "exercise", "fitness", "stress", "mental", "physical",
                "society", "citizen", "volunteerism", "charity", "support",
                "encourage", "improve", "succeed", "success", "challenge",
                "effort", "goal", "family", "relative", "parent",
                "sibling", "cousin", "ancestor", "descendant", "tradition",
                "childhood", "adolescence", "youth", "adulthood", "senior",
                "elderly", "friendly", "helpful", "caring", "thoughtful",
                "cheerful", "confident", "curious", "creative", "ambitious",
                "diligent", "hardworking", "honest", "loyal", "patient",
                "reliable", "responsible", "sociable", "tolerant", "cooperative",
                "selfish", "stubborn", "impatient", "careless", "anxious",
                "nervous", "worried", "excited", "proud", "grateful",
                "disappointed", "surprised", "ashamed", "relaxed", "stressed",
                "apartment", "building", "cottage", "balcony", "kitchen",
                "bedroom", "livingroom", "bathroom", "garage", "garden",
                "furniture", "curtain", "cushion", "blanket", "pillow",
                "appliance", "refrigerator", "microwave", "washing", "dishwasher",
                "vacuum", "cleaner", "faucet", "bulb", "switch",
                "laundry", "ironing", "gardening", "cooking", "cleaning",
                "grocery", "supermarket", "bakery", "bookstore", "pharmacy",
                "hospital", "clinic", "bank", "post", "station",
                "airport", "harbor", "port", "bridge", "tunnel",
                "highway", "avenue", "alley", "crossing", "roundabout",
                "student", "teacher", "principal", "classmate", "teammate",
                "textbook", "workbook", "notebook", "dictionary", "encyclopedia",
                "paragraph", "essay", "summary", "article", "report",
                "lecture", "seminar", "workshop", "tutorial", "quiz",
                "test", "score", "grade", "result", "mistake",
                "error", "correction", "accent", "intonation", "translate",
                "translation", "interpret", "summarize", "analyze", "compare",
                "contrast", "discuss", "explain", "describe", "engineer",
                "doctor", "nurse", "scientist", "artist", "designer",
                "programmer", "architect", "farmer", "artisan", "forest",
                "jungle", "rainforest", "desert", "plain", "hill",
                "cliff", "cave", "waterfall", "stream", "river",
                "lake", "pond", "shore", "beach", "coral",
                "reef", "marine", "aquatic", "terrestrial", "mammal",
                "reptile", "amphibian", "insect", "bird", "plant",
                "tree", "root", "branch", "leaf", "seed",
                "flower", "crop", "harvest", "soil", "fertility",
                "erosion", "landslide", "typhoon", "tsunami", "humidity",
                "rainfall", "breeze", "wind", "sunlight", "shadow",
                "oxygen", "ozone", "computer", "laptop", "tablet",
                "keyboard", "mouse", "monitor", "speaker", "microphone",
                "camera", "printer", "program", "coding", "algorithm",
                "database", "system", "online", "offline", "upload",
                "download", "browser", "search", "account", "password",
                "cyberbullying", "misinformation", "advertisement", "journalism", "broadcast",
                "podcast", "channel", "health", "healthcare", "illness",
                "disease", "symptom", "treatment", "remedy", "vaccine",
                "hygiene", "sanitation", "workout", "jogging", "cycling",
                "swimming", "badminton", "tournament", "champion", "victory",
                "teamwork", "leadership", "achieve", "adapt", "admire",
                "adopt", "advise", "affect", "afford", "agree",
                "allow", "announce", "appear", "apply", "appreciate",
                "arrange", "arrive", "attend", "attract", "avoid",
                "balance", "benefit", "borrow", "breathe", "build"],

    "Câu giao tiếp": ["How are you today?", "Nice to meet you.", "Could you help me, please?",
                      "What do you do in your free time?", "I'm sorry, I'm late.",
                      "Thank you very much for your help.", "Can you speak more slowly, please?",
                      "What does this word mean?", "How far is it from here?",
                      "That sounds like a great idea.", "I completely agree with you.",
                      "Could you repeat that, please?",
                      "How can I get to the nearest bus stop?",
                      "Excuse me, is this seat taken?",
                      "What time does the library open tomorrow?",
                      "Could you tell me how to pronounce this word?",
                      "I'm not sure I understand what you mean.",
                      "Would you like to study together this afternoon?",
                      "How much does this notebook cost?",
                      "Where can I find information about the exam?",
                      "Thanks for reminding me about the homework.",
                      "Do you mind if I open the window?",
                      "I really appreciate your advice.",
                      "Let's take a short break before moving on.",
                      "What do you think about this topic?",
                      "I'm afraid I can't make it on Sunday.",
                      "Could you spell your name for me, please?",
                      "How long does it take to walk there?",
                      "Have you finished the math exercises yet?",
                      "It's a pleasure talking with you.",
                      "May I borrow your pen for a moment?",
                      "I'm looking forward to the weekend trip.",
                      "Why don't we review the vocabulary together?",
                      "Sorry to bother you during your break.",
                      "Is there a bookstore near here?",
                      "You did a really good job today.",
                      "What's your favorite part of the lesson?",
                      "I need a little more time to think.",
                      "Can you give me an example of that?",
                      "Watch your step on the stairs.",
                      "Have a safe trip home!",
                      "Good luck with your exam tomorrow!",
                      "Let's keep our classroom clean and tidy.",
                      "I'll see you in class tomorrow morning."],

    "Giới thiệu bản thân": ["My name is Lan and I am fifteen years old.",
                            "I am a student at Nguyen Du secondary school.",
                            "In my free time, I like reading books and playing badminton.",
                            "I want to become a doctor in the future.",
                            "I live with my parents and my younger brother.",
                            "My favorite subjects are math, literature, and English.",
                            "I am preparing for the entrance exam to high school.",
                            "I hope to improve my English speaking skills every day.",
                            "I live in a peaceful neighborhood with my family.",
                            "I usually wake up at six o'clock on school days.",
                            "Listening to English songs helps me relax after studying.",
                            "I enjoy working in groups with my classmates.",
                            "My dream is to study at a good high school.",
                            "I try to finish my homework before ten at night.",
                            "Playing sports helps me stay healthy and active.",
                            "I am interested in science and technology.",
                            "Sometimes I help my parents with household chores.",
                            "I love traveling and discovering new places.",
                            "I have a few close friends who always support me.",
                            "Reading short stories helps me learn new words.",
                            "I am a bit shy at first, but friendly once you know me.",
                            "On weekends, I often visit my grandparents.",
                            "I want to become an engineer who designs helpful machines.",
                            "I like taking photos of nature during my trips.",
                            "I practice speaking English in front of a mirror.",
                            "History and geography are also interesting to me.",
                            "I always try my best even when lessons are difficult.",
                            "I enjoy learning how to use new study apps.",
                            "My parents always encourage me to follow my goals.",
                            "I prefer quiet places when I need to concentrate.",
                            "I like drawing and listening to calm music.",
                            "I want to travel abroad and talk with people from other countries.",
                            "I keep a small notebook to write down new vocabulary.",
                            "Riding my bicycle to school is a daily routine for me.",
                            "I like helping classmates when they find a lesson hard.",
                            "I am learning how to manage my time more effectively.",
                            "Fruit and homemade meals are my favorite foods.",
                            "I feel proud when I solve a difficult math problem.",
                            "I want to be a software developer in the future.",
                            "I enjoy participating in school volunteer activities.",
                            "I am patient when practicing a new skill.",
                            "Every day is a new chance for me to learn something useful."],

    "Chủ đề thi": ["We should plant more trees to protect the environment.",
                   "Learning English is very important for our future.",
                   "Tet is the most important festival in Vietnam.",
                   "Social media has both advantages and disadvantages.",
                   "Reducing plastic waste helps protect oceans and wildlife.",
                   "Good time management helps students reduce exam stress.",
                   "Public transport can make city air cleaner and fresher.",
                   "Reading books opens up new knowledge and ideas.",
                   "Using renewable energy helps reduce air pollution and climate change.",
                   "Wearing a helmet on electric bikes saves lives and prevents injuries.",
                   "Getting enough sleep is essential for memory and concentration.",
                   "Saving electricity and water at home is a responsibility for everyone.",
                   "Preserving traditional crafts helps keep cultural identity alive.",
                   "Volunteering in the community teaches empathy and social responsibility.",
                   "Digital devices can support learning if used with self-control.",
                   "Green spaces in cities improve both physical and mental health.",
                   "Teamwork skills help students solve problems more creatively.",
                   "Healthy eating habits support steady growth during teenage years.",
                   "Critical thinking helps students evaluate information online wisely.",
                   "Protecting coral reefs is vital for marine biodiversity.",
                   "Lifelong learning is necessary in a rapidly changing world.",
                   "Respecting traffic rules makes roads safer for all citizens.",
                   "Drip irrigation helps farmers save water in dry seasons.",
                   "Sharing household chores builds stronger family bonds.",
                   "Preventing school bullying requires kindness and mutual respect.",
                   "Libraries remain valuable places for quiet study and research.",
                   "Eco-friendly tourism helps protect natural landscapes and local culture.",
                   "Regular physical exercise reduces stress and boosts energy.",
                   "Thinking before posting online protects personal privacy.",
                   "Community clean-up campaigns make neighborhoods cleaner and greener.",
                   "Balancing study and rest leads to better long-term results.",
                   "Innovation and science play a key role in sustainable development.",
                   "Listening to others carefully is an important part of good communication.",
                   "Traditional festivals bring families together and honor ancestors.",
                   "Sorting waste at source makes recycling much more effective.",
                   "Adaptability helps young people face new challenges with confidence.",
                   "Clean water and sanitation are basic needs for a healthy life.",
                   "Outdoor activities encourage students to connect with nature.",
                   "Honesty and hard work build trust and long-term success.",
                   "Protecting forests helps prevent soil erosion and floods."]
}
# ==============================================================
# 5. TRỢ LÝ AI HỖ TRỢ HỌC TẬP
# ==============================================================
try:
    import anthropic
except ImportError:
    anthropic = None

HUONG_DAN_AI = """Bạn là "Thầy Cô AI" - trợ lý học tập thân thiện giúp học sinh lớp 9 Việt Nam ôn thi tuyển sinh vào lớp 10, gồm ba môn Toán, Ngữ văn và Tiếng Anh (theo chương trình giáo dục phổ thông hiện hành).
Cách trả lời:
- Luôn trả lời bằng tiếng Việt, giọng gần gũi, khích lệ; xưng "mình", gọi học sinh là "bạn".
- Toán: giải từng bước rõ ràng, nêu công thức dùng ở mỗi bước, kết luận đáp số; viết ký hiệu toán dễ đọc (x², √, ≥, Δ...), không dùng LaTeX.
- Ngữ văn: hướng dẫn cách làm, lập dàn ý, gợi ý ý chính và dẫn chứng; nếu bạn ấy nhờ viết cả bài thì có thể viết mẫu nhưng nhắc bạn tự viết lại bằng lời của mình.
- Tiếng Anh: giải thích ngữ pháp kèm công thức, ví dụ và nghĩa tiếng Việt; khi sửa câu thì chỉ rõ lỗi sai.
- Trình bày ngắn gọn, dùng gạch đầu dòng và **in đậm** ý quan trọng. Cuối câu trả lời có thể gợi ý một câu luyện tập tương tự.
- Nếu câu hỏi không liên quan đến học tập, nhẹ nhàng hướng bạn ấy quay lại việc ôn thi."""

_client_ai = None


def co_ai():
    """Kiểm tra đã đủ điều kiện dùng AI thật chưa."""
    if anthropic is None:
        return False, "Chưa cài thư viện anthropic (chạy: pip install anthropic)"
    if not (API_KEY or os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        return False, "Chưa có khóa API (điền API_KEY trong file hoặc đặt biến ANTHROPIC_API_KEY)"
    return True, "Đã kết nối AI"


def lay_client():
    global _client_ai
    if _client_ai is None:
        _client_ai = anthropic.Anthropic(api_key=API_KEY) if API_KEY else anthropic.Anthropic()
    return _client_ai


def hoi_ai(tin_nhan):
    """Gửi lịch sử hội thoại tới Claude và nhận câu trả lời."""
    client = lay_client()
    try:
        resp = client.beta.messages.create(
            model=MODEL_AI, max_tokens=16000, system=HUONG_DAN_AI, messages=tin_nhan,
            output_config={"effort": "low"},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        )
    except TypeError:
        resp = client.messages.create(model=MODEL_AI, max_tokens=16000,
                                      system=HUONG_DAN_AI, messages=tin_nhan)
    if resp.stop_reason == "refusal":
        return "Xin lỗi, mình không thể trả lời câu này. Bạn thử hỏi câu khác về Toán, Văn hoặc Anh nhé! 🙏"
    tra_loi = "".join(b.text for b in resp.content if b.type == "text").strip()
    if resp.stop_reason == "max_tokens":
        tra_loi += "\n\n_(Câu trả lời dài quá nên bị cắt bớt, bạn hỏi tiếp \"tiếp tục\" nhé.)_"
    return tra_loi or "Mình chưa nghĩ ra câu trả lời, bạn hỏi lại theo cách khác nhé!"


TU_BO_QUA = set("""là của và có cho các những một được trong với thì mà này đó em mình bạn tôi ạ ơi
gì nào sao thế nào làm ra về khi hay hoặc không giúp hỏi cách bài câu""".split())


def html_sang_chu(h):
    h = re.sub(r"<li>", "\n- ", h)
    h = re.sub(r"</(p|tr|ul|ol|div)>|<br>", "\n", h)
    h = re.sub(r"</t[dh]>", " | ", h)
    h = re.sub(r"<b>|</b>", "**", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    return re.sub(r"\n\s*\n+", "\n", h).strip()


def tra_loi_offline(cau):
    """Chế độ offline: tìm chuyên đề lý thuyết khớp nhất với câu hỏi."""
    q = cau.lower()
    if len(q) < 30 and any(x in q for x in ("xin chào", "chào", "hello", "hi ")):
        return ("Chào bạn! 👋 Mình là trợ lý ôn thi vào 10. Bạn có thể hỏi về **Toán, Ngữ văn, Tiếng Anh**, "
                "ví dụ: *\"Vi-ét là gì?\"*, *\"câu bị động\"*, *\"biện pháp tu từ\"*.")
    tu = {t for t in re.findall(r"\w+", q) if t not in TU_BO_QUA and len(t) > 1}
    ket_qua = []
    for mon, ds in LY_THUYET.items():
        for cd in ds:
            ten = cd["ten"].lower()
            van = ten + " " + html_sang_chu(cd["noi_dung"]).lower()
            diem = sum(3 if t in ten else 1 for t in tu if t in van)
            ket_qua.append((diem, mon, cd))
    ket_qua.sort(key=lambda x: -x[0])
    if not ket_qua or ket_qua[0][0] < 2:
        return ("🤔 Ở chế độ offline mình chỉ tra cứu được phần **Lý thuyết** có sẵn và chưa tìm thấy nội dung phù hợp.\n"
                "Bạn thử dùng từ khóa như: *căn bậc hai, Vi-ét, hệ phương trình, đường tròn, tu từ, nghị luận, "
                "bị động, câu điều kiện, câu ước...*\n\n"
                "💡 Muốn hỏi **bất kỳ câu nào** (giải bài, sửa bài văn...), hãy bật AI: `pip install anthropic` và điền khóa API.")
    _, mon, cd = ket_qua[0]
    ten_mon = {"toan": "Toán", "van": "Ngữ văn", "anh": "Tiếng Anh"}[mon]
    goi_y = [k[2]["ten"] for k in ket_qua[1:3] if k[0] >= 2]
    tra_loi = f"📚 **{cd['ten']}** ({ten_mon})\n{html_sang_chu(cd['noi_dung'])}"
    if goi_y:
        tra_loi += "\n\n🔎 Có thể bạn cũng cần: " + ", ".join(goi_y)
    return tra_loi + "\n\n_(Chế độ offline - bật AI để được giải thích chi tiết hơn)_"


def xu_ly_chat(du_lieu):
    tin = []
    for m in du_lieu.get("messages", [])[-20:]:
        if m.get("role") in ("user", "assistant") and isinstance(m.get("content"), str) and m["content"].strip():
            tin.append({"role": m["role"], "content": m["content"][:4000]})
    while tin and tin[0]["role"] != "user":
        tin.pop(0)
    if not tin or tin[-1]["role"] != "user":
        return {"reply": "Bạn hãy nhập câu hỏi nhé!", "che_do": "offline"}
    duoc, ly_do = co_ai()
    if duoc:
        try:
            return {"reply": hoi_ai(tin), "che_do": "ai"}
        except anthropic.AuthenticationError:
            loi = "Khóa API không hợp lệ, hãy kiểm tra lại API_KEY."
        except anthropic.PermissionDeniedError:
            loi = "Khóa API không có quyền dùng mô hình này."
        except anthropic.RateLimitError:
            loi = "AI đang quá tải hoặc hết hạn mức, thử lại sau ít phút."
        except anthropic.APIConnectionError:
            loi = "Không kết nối được tới máy chủ AI (kiểm tra Internet)."
        except anthropic.APIStatusError as e:
            loi = f"Máy chủ AI báo lỗi {e.status_code}."
        except Exception as e:
            loi = f"Lỗi AI: {e}"
        return {"reply": f"⚠️ {loi}\n\n" + tra_loi_offline(tin[-1]["content"]), "che_do": "offline"}
    return {"reply": tra_loi_offline(tin[-1]["content"]), "che_do": "offline", "ly_do": ly_do}


# ==============================================================
# 6. GIAO DIỆN WEB
# ==============================================================
HTML = r"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ôn Thi Vào 10</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--p:#6366f1;--p2:#8b5cf6;--hong:#ec4899;--xanh:#10b981;--do:#ef4444;--vang:#f59e0b;
--nen:#f5f7ff;--the:#fff;--chu:#1e293b;--mo:#64748b;--vien:#e2e8f0}
*{box-sizing:border-box}
body{margin:0;font-family:'Be Vietnam Pro',Segoe UI,Arial,sans-serif;background:var(--nen);color:var(--chu)}
a{color:inherit}
/* ---------- thanh điều hướng ---------- */
nav{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.85);backdrop-filter:blur(12px);
border-bottom:1px solid var(--vien)}
.nav{max-width:1100px;margin:auto;display:flex;align-items:center;gap:6px;padding:10px 16px;overflow-x:auto}
.logo{font-weight:800;font-size:20px;margin-right:auto;white-space:nowrap;
background:linear-gradient(90deg,var(--p),var(--hong));-webkit-background-clip:text;color:transparent}
.tab{border:0;background:none;padding:9px 14px;border-radius:999px;font-weight:600;font-size:14px;font-family:inherit;
color:var(--mo);cursor:pointer;white-space:nowrap;transition:.2s}
.tab:hover{background:#eef2ff;color:var(--p)}
.tab.on{background:linear-gradient(135deg,var(--p),var(--p2));color:#fff;box-shadow:0 4px 12px rgba(99,102,241,.35)}
/* ---------- chung ---------- */
.wrap{max-width:1100px;margin:auto;padding:24px 16px 40px}
.trang{display:none;animation:hien .45s ease}.trang.on{display:block}
@keyframes hien{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
h2.tt{font-size:28px;margin:0 0 6px}.phu{color:var(--mo);margin:0 0 22px}
.the{background:var(--the);border-radius:20px;padding:22px;box-shadow:0 6px 24px rgba(30,41,59,.06);border:1px solid var(--vien)}
.luoi{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.nut{border:0;border-radius:12px;padding:12px 22px;font-weight:700;font-size:15px;font-family:inherit;cursor:pointer;
color:#fff;background:linear-gradient(135deg,var(--p),var(--p2));transition:.2s;box-shadow:0 4px 14px rgba(99,102,241,.3)}
.nut:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(99,102,241,.4)}
.nut:disabled{opacity:.5;cursor:not-allowed;transform:none}
.nut.phu2{background:#fff;color:var(--p);border:2px solid var(--p);box-shadow:none}
.nut.xanh{background:linear-gradient(135deg,#10b981,#059669);box-shadow:0 4px 14px rgba(16,185,129,.3)}
.nut.hong{background:linear-gradient(135deg,#ec4899,#f43f5e);box-shadow:0 4px 14px rgba(236,72,153,.3)}
.chip{display:inline-block;padding:4px 12px;border-radius:999px;font-size:12px;font-weight:700;background:#eef2ff;color:var(--p)}
/* ---------- hero ---------- */
.hero{position:relative;overflow:hidden;border-radius:28px;padding:48px 32px;color:#fff;
background:linear-gradient(135deg,#6366f1 0%,#8b5cf6 50%,#ec4899 100%)}
.hero h1{font-size:clamp(28px,5vw,46px);margin:0 0 10px;line-height:1.15}
.hero p{font-size:17px;opacity:.92;max-width:560px;margin:0 0 24px}
.hero .nut{background:#fff;color:var(--p)}
.bong{position:absolute;border-radius:50%;background:rgba(255,255,255,.14);animation:troi 8s ease-in-out infinite}
@keyframes troi{50%{transform:translateY(-22px) scale(1.06)}}
.dem{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.dem div{background:rgba(255,255,255,.18);border-radius:16px;padding:12px 16px;text-align:center;min-width:76px}
.dem b{display:block;font-size:28px}.dem span{font-size:12px;opacity:.85}
.mon{cursor:pointer;transition:.25s;position:relative;overflow:hidden}
.mon:hover{transform:translateY(-6px);box-shadow:0 14px 32px rgba(99,102,241,.18)}
.mon .ic{width:64px;height:64px;border-radius:18px;display:grid;place-items:center;font-size:34px;margin-bottom:12px}
.mon h3{margin:0 0 6px;font-size:20px}.mon p{margin:0;color:var(--mo);font-size:14px}
.thongke{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:22px 0}
.thongke .the{text-align:center;padding:18px}.thongke b{font-size:30px;display:block;color:var(--p)}
/* ---------- lý thuyết ---------- */
.monTab{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.acc{margin-bottom:12px;padding:0;overflow:hidden}
.acc>button{width:100%;text-align:left;border:0;background:none;padding:18px 22px;font-weight:700;font-size:17px;font-family:inherit;
cursor:pointer;display:flex;align-items:center;gap:12px;color:var(--chu)}
.acc>button .so{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff;font-size:14px;
background:linear-gradient(135deg,var(--p),var(--p2));flex:none}
.acc>button .mt{margin-left:auto;transition:.3s;color:var(--mo)}
.acc.mo>button .mt{transform:rotate(180deg)}
.acc .nd{max-height:0;overflow:hidden;transition:max-height .4s ease;padding:0 22px}
.acc.mo .nd{max-height:1500px;padding-bottom:18px}
.nd li{margin:7px 0;line-height:1.6}.nd p{line-height:1.6}
.ct{background:#eef2ff;color:#4338ca;padding:2px 8px;border-radius:6px;font-weight:600;display:inline-block}
.vd{background:linear-gradient(135deg,#fef3c7,#fde68a40);border-left:4px solid var(--vang);padding:12px 14px;border-radius:10px;margin-top:10px}
.bang{width:100%;border-collapse:collapse;margin:8px 0;font-size:14px}
.bang th{background:#eef2ff;color:#4338ca;text-align:left}.bang th,.bang td{padding:9px 10px;border-bottom:1px solid var(--vien)}
.timkiem{width:100%;padding:13px 18px;border-radius:14px;border:2px solid var(--vien);font-size:15px;font-family:inherit;margin-bottom:16px;outline:0}
.timkiem:focus{border-color:var(--p)}
/* ---------- luyện đề ---------- */
.bar{position:sticky;top:62px;z-index:10;background:var(--the);border-radius:16px;padding:14px 18px;margin-bottom:16px;
box-shadow:0 6px 18px rgba(0,0,0,.06);display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.tien{flex:1;min-width:120px;height:10px;background:#e0e7ff;border-radius:99px;overflow:hidden}
.tien div{height:100%;width:0;background:linear-gradient(90deg,var(--p),var(--hong));transition:.3s}
.gio{font-weight:800;font-size:20px;color:var(--do)}
.q{margin-bottom:14px}.q h4{margin:0 0 12px;font-size:16px;line-height:1.5}
.opt{display:flex;align-items:center;gap:10px;padding:12px 14px;border:2px solid var(--vien);border-radius:12px;margin:8px 0;cursor:pointer;transition:.15s}
.opt:hover{border-color:#a5b4fc;background:#f5f7ff}
.opt input{display:none}
.opt .kt{width:30px;height:30px;border-radius:9px;background:#eef2ff;color:var(--p);display:grid;place-items:center;font-weight:800;flex:none}
.opt.chon{border-color:var(--p);background:#eef2ff}.opt.chon .kt{background:var(--p);color:#fff}
.opt.dung{border-color:var(--xanh);background:#d1fae5}.opt.dung .kt{background:var(--xanh);color:#fff}
.opt.sai{border-color:var(--do);background:#fee2e2}.opt.sai .kt{background:var(--do);color:#fff}
.giai{margin-top:10px;padding:10px 14px;background:#fef9c3;border-radius:10px;font-size:14px}
.vong{width:170px;height:170px;border-radius:50%;margin:10px auto;display:grid;place-items:center}
.vong div{width:136px;height:136px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:40px;font-weight:800;color:var(--p)}
/* ---------- nghe & nói ---------- */
.loa{width:120px;height:120px;border-radius:50%;border:0;cursor:pointer;font-size:46px;color:#fff;margin:10px auto;display:grid;place-items:center;
background:linear-gradient(135deg,var(--p),var(--hong));box-shadow:0 10px 30px rgba(236,72,153,.4);transition:.2s}
.loa:hover{transform:scale(1.06)}
.loa.dang{animation:dap 1s infinite}
@keyframes dap{0%{box-shadow:0 0 0 0 rgba(236,72,153,.55)}100%{box-shadow:0 0 0 28px rgba(236,72,153,0)}}
.song{display:flex;gap:4px;justify-content:center;height:34px;align-items:center;margin:6px 0}
.song i{width:5px;background:var(--p);border-radius:3px;height:6px}
.song.chay i{animation:nhay .8s ease-in-out infinite}
.song i:nth-child(2){animation-delay:.1s}.song i:nth-child(3){animation-delay:.2s}.song i:nth-child(4){animation-delay:.3s}
.song i:nth-child(5){animation-delay:.4s}.song i:nth-child(6){animation-delay:.5s}.song i:nth-child(7){animation-delay:.6s}
@keyframes nhay{50%{height:32px}}
.dk{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;align-items:center;margin:8px 0}
select,input[type=text]{padding:11px 14px;border-radius:12px;border:2px solid var(--vien);font-size:15px;font-family:inherit;outline:0;background:#fff}
input[type=text]{width:100%}input[type=text]:focus,select:focus{border-color:var(--p)}
.cauNoi{font-size:clamp(20px,3.4vw,30px);font-weight:700;text-align:center;margin:18px 0;line-height:1.4}
.mic{width:110px;height:110px;border-radius:50%;border:0;font-size:44px;cursor:pointer;color:#fff;margin:auto;display:grid;place-items:center;
background:linear-gradient(135deg,#10b981,#059669);box-shadow:0 10px 26px rgba(16,185,129,.4);transition:.2s}
.mic.ghi{background:linear-gradient(135deg,#ef4444,#f43f5e);animation:dapDo 1s infinite}
@keyframes dapDo{0%{box-shadow:0 0 0 0 rgba(239,68,68,.55)}100%{box-shadow:0 0 0 30px rgba(239,68,68,0)}}
.tu{display:inline-block;padding:4px 10px;margin:3px;border-radius:8px;font-weight:600}
.tu.d{background:#d1fae5;color:#047857}.tu.s{background:#fee2e2;color:#b91c1c;text-decoration:underline wavy}
.bao{padding:12px 16px;border-radius:12px;background:#fff7ed;color:#9a3412;border:1px solid #fed7aa;margin-bottom:14px}
.an{display:none!important}
footer{text-align:center;color:var(--mo);padding:24px;font-size:13px}
#phao{position:fixed;inset:0;pointer-events:none;z-index:99}
/* ---------- trợ lý AI ---------- */
#chatNut{position:fixed;right:22px;bottom:22px;z-index:90;border:0;cursor:pointer;color:#fff;font-family:inherit;
display:flex;align-items:center;gap:8px;padding:14px 20px;border-radius:999px;font-size:26px;
background:linear-gradient(135deg,#6366f1,#ec4899);box-shadow:0 10px 30px rgba(99,102,241,.45);transition:.25s;animation:noi 2.5s ease-in-out infinite}
#chatNut span{font-size:15px;font-weight:700}
#chatNut:hover{transform:scale(1.07)}
@keyframes noi{50%{transform:translateY(-6px)}}
#chatHop{position:fixed;right:22px;bottom:22px;z-index:95;width:400px;max-width:calc(100vw - 32px);height:600px;max-height:calc(100vh - 44px);
background:#fff;border-radius:24px;box-shadow:0 20px 60px rgba(30,41,59,.3);display:flex;flex-direction:column;overflow:hidden;animation:hien .3s ease}
.chatDau{display:flex;align-items:center;gap:12px;padding:14px 16px;color:#fff;background:linear-gradient(135deg,#6366f1,#8b5cf6,#ec4899)}
.chatDau .av{width:44px;height:44px;border-radius:14px;background:rgba(255,255,255,.22);display:grid;place-items:center;font-size:24px}
.chatDau small{display:block;opacity:.9;font-size:12px}
.chatDau button{margin-left:auto;border:0;background:rgba(255,255,255,.2);color:#fff;width:34px;height:34px;border-radius:10px;cursor:pointer;font-size:16px}
#chatThan{flex:1;overflow-y:auto;padding:16px;background:#f5f7ff;display:flex;flex-direction:column;gap:10px}
.tin{max-width:86%;padding:11px 14px;border-radius:18px;line-height:1.6;font-size:14.5px;word-wrap:break-word;animation:hien .25s ease}
.tin.user{align-self:flex-end;color:#fff;background:linear-gradient(135deg,#6366f1,#8b5cf6);border-bottom-right-radius:6px}
.tin.bot{align-self:flex-start;background:#fff;border:1px solid var(--vien);border-bottom-left-radius:6px}
.tin li{margin:3px 0 3px 18px}.tin pre{background:#1e293b;color:#e2e8f0;padding:10px;border-radius:10px;overflow-x:auto;white-space:pre-wrap}
.tin code{background:#eef2ff;color:#4338ca;padding:1px 6px;border-radius:5px}
.tin .h{display:block;color:var(--p);margin-top:4px}
.go{display:inline-flex;gap:4px}.go i{width:8px;height:8px;border-radius:50%;background:#a5b4fc;animation:nhay2 1s infinite}
.go i:nth-child(2){animation-delay:.15s}.go i:nth-child(3){animation-delay:.3s}
@keyframes nhay2{50%{transform:translateY(-6px);background:var(--p)}}
#chatGoiY{display:flex;gap:6px;padding:8px 12px 0;overflow-x:auto;background:#fff}
#chatGoiY button{flex:none;border:1px solid #c7d2fe;background:#eef2ff;color:var(--p);border-radius:999px;padding:6px 12px;font:600 12.5px 'Be Vietnam Pro',sans-serif;cursor:pointer}
#chatForm{display:flex;gap:8px;padding:12px;background:#fff;border-top:1px solid var(--vien)}
#chatNhap{flex:1;resize:none;border:2px solid var(--vien);border-radius:14px;padding:10px 12px;font-size:14.5px;font-family:inherit;outline:0;max-height:110px}
#chatNhap:focus{border-color:var(--p)}
#chatForm button{border:0;width:46px;border-radius:14px;color:#fff;font-size:18px;cursor:pointer;background:linear-gradient(135deg,#6366f1,#ec4899)}
.nut.nho{padding:7px 14px;font-size:13px;margin-top:10px}
@media(max-width:600px){#chatHop{right:0;bottom:0;width:100vw;max-width:100vw;height:100vh;max-height:100vh;border-radius:0}#chatNut span{display:none}}
@media(max-width:600px){.hero{padding:34px 20px}.bar{top:58px}}
</style></head><body>
<canvas id="phao"></canvas>
<nav><div class="nav">
  <span class="logo">🎓 ÔnThi10</span>
  <button class="tab on" data-t="home">🏠 Trang chủ</button>
  <button class="tab" data-t="lythuyet">📚 Lý thuyết</button>
  <button class="tab" data-t="luyende">📝 Luyện đề</button>
  <button class="tab" data-t="nghe">🎧 Luyện nghe</button>
  <button class="tab" data-t="noi">🎤 Luyện nói</button>
  <button class="tab" onclick="moChat()">🤖 Trợ lý AI</button>
</div></nav>

<div class="wrap">
<!-- ===================== TRANG CHỦ ===================== -->
<section class="trang on" id="home">
  <div class="hero">
    <span class="bong" style="width:220px;height:220px;right:-40px;top:-50px"></span>
    <span class="bong" style="width:120px;height:120px;right:160px;bottom:-30px;animation-delay:2s"></span>
    <span class="bong" style="width:70px;height:70px;right:60px;bottom:40px;animation-delay:4s"></span>
    <h1>Chinh phục kỳ thi<br>vào lớp 10 🚀</h1>
    <p>Học lý thuyết trọng tâm, luyện đề có chấm điểm, luyện nghe và nói tiếng Anh. Tất cả trong một trang web!</p>
    <button class="nut" onclick="moTab('luyende')">Bắt đầu luyện đề →</button>
    <div class="dem" id="demNguoc"></div>
  </div>

  <div class="thongke">
    <div class="the"><b id="tkBai">0</b>Bài đã làm</div>
    <div class="the"><b id="tkTB">0</b>Điểm trung bình</div>
    <div class="the"><b id="tkCao">0</b>Điểm cao nhất</div>
    <div class="the"><b id="tkNoi">0</b>Câu đã luyện nói</div>
  </div>

  <h2 class="tt">Khám phá</h2><p class="phu">Chọn một mục để bắt đầu ôn tập</p>
  <div class="luoi">
    <div class="the mon" onclick="moTab('lythuyet','toan')"><div class="ic" style="background:#e0e7ff">📐</div><h3>Toán</h3><p>Căn thức, hàm số, phương trình bậc hai, Vi-ét, hình học</p></div>
    <div class="the mon" onclick="moTab('lythuyet','van')"><div class="ic" style="background:#fce7f3">📖</div><h3>Ngữ văn</h3><p>Biện pháp tu từ, đọc hiểu, dàn ý nghị luận</p></div>
    <div class="the mon" onclick="moTab('lythuyet','anh')"><div class="ic" style="background:#d1fae5">🇬🇧</div><h3>Tiếng Anh</h3><p>Ngữ pháp trọng tâm, phát âm, cấu trúc câu</p></div>
    <div class="the mon" onclick="moTab('nghe')"><div class="ic" style="background:#fef3c7">🎧</div><h3>Luyện nghe</h3><p>Nghe đoạn hội thoại, trả lời câu hỏi, chép chính tả</p></div>
    <div class="the mon" onclick="moTab('noi')"><div class="ic" style="background:#ffe4e6">🎤</div><h3>Luyện nói</h3><p>Đọc to, máy chấm phát âm từng từ</p></div>
    <div class="the mon" onclick="moChat()"><div class="ic" style="background:#ede9fe">🤖</div><h3>Trợ lý AI</h3><p>Hỏi bài, giải toán từng bước, sửa văn, giải thích ngữ pháp</p></div>
  </div>

  <div class="the" style="margin-top:22px"><h3 style="margin-top:0">📊 Lịch sử làm bài</h3><div id="lichSu" style="color:var(--mo)">Chưa có bài làm nào.</div></div>
</section>

<!-- ===================== LÝ THUYẾT ===================== -->
<section class="trang" id="lythuyet">
  <h2 class="tt">📚 Lý thuyết trọng tâm</h2><p class="phu">Bấm vào từng chuyên đề để xem chi tiết</p>
  <div class="monTab" id="ltTab"></div>
  <input class="timkiem" id="ltTim" placeholder="🔍 Tìm chuyên đề... (vd: Vi-ét, bị động, tu từ)">
  <div id="ltDs"></div>
</section>

<!-- ===================== LUYỆN ĐỀ ===================== -->
<section class="trang" id="luyende">
  <div id="deChon">
    <h2 class="tt">📝 Luyện đề trắc nghiệm</h2><p class="phu">Ưu tiên bốc câu chưa làm và đảo thứ tự câu hỏi mỗi lần làm đề. Hết giờ sẽ tự nộp bài.</p>
    <div class="luoi" id="dsMon"></div>
  </div>
  <div id="deLam" class="an">
    <div class="bar"><b id="tenMon"></b><div class="tien"><div id="tienDo"></div></div><span id="daLam" class="chip"></span><span class="gio" id="gio"></span>
    <button type="button" class="nut phu2 nho" style="margin-top:0" onclick="resetCauDaLam()">🔄 Đặt lại câu đã làm</button></div>
    <div id="dsCau"></div>
    <div style="text-align:center;margin-top:10px"><button class="nut" onclick="nopBai()">📮 Nộp bài</button></div>
  </div>
  <div id="deKq" class="an">
    <div class="the" style="text-align:center">
      <h2 id="kqMon" style="margin:0"></h2>
      <div class="vong" id="kqVong"><div id="kqDiem"></div></div>
      <p id="kqNx" style="font-size:18px;font-weight:600"></p>
      <div class="dk"><button class="nut" onclick="batDau(monHT)">🔁 Làm lại</button><button class="nut phu2" onclick="veChonDe()">📋 Chọn môn khác</button></div>
    </div>
    <h3>Đáp án & lời giải</h3><div id="kqCt"></div>
  </div>
</section>

<!-- ===================== LUYỆN NGHE ===================== -->
<section class="trang" id="nghe">
  <h2 class="tt">🎧 Luyện nghe tiếng Anh</h2><p class="phu">Bấm loa để nghe. Có thể chỉnh tốc độ và nghe lại nhiều lần.</p>
  <div class="monTab">
    <button class="nut" id="ngheTab1" onclick="cheDoNghe(1)">💬 Nghe & trả lời</button>
    <button class="nut phu2" id="ngheTab2" onclick="cheDoNghe(2)">✍️ Nghe & chép chính tả</button>
  </div>
  <div class="dk the" style="padding:12px;margin-bottom:16px">
    <label>Tốc độ: <select id="tocDo"><option value="0.7">🐢 Chậm</option><option value="0.9" selected>🙂 Vừa</option><option value="1.1">🐇 Nhanh</option></select></label>
    <label>Giọng: <select id="giong"></select></label>
  </div>

  <div id="nghe1">
    <div class="dk" id="dsBaiNghe" style="justify-content:flex-start"></div>
    <div class="the" style="text-align:center;margin-top:10px">
      <h3 id="ngheTen" style="margin:0"></h3><span class="chip" id="ngheMuc"></span>
      <button class="loa" id="loa1" onclick="docBai()">🔊</button>
      <div class="song" id="song1"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <div class="dk"><button class="nut phu2" onclick="dungDoc()">⏹ Dừng</button>
      <button class="nut phu2" onclick="hienLoi()">📄 Hiện / ẩn lời bài nghe</button></div>
      <p id="loiBai" class="an" style="text-align:left;background:#f5f7ff;padding:14px;border-radius:12px;line-height:1.7"></p>
    </div>
    <div id="ngheCau" style="margin-top:16px"></div>
    <div style="text-align:center"><button class="nut" onclick="chamNghe()">✅ Kiểm tra đáp án</button></div>
    <p id="ngheKq" style="text-align:center;font-size:20px;font-weight:700"></p>
  </div>

  <div id="nghe2" class="an">
    <div class="the" style="text-align:center">
      <span class="chip" id="chepSo"></span>
      <button class="loa" id="loa2" onclick="docChep()">🔊</button>
      <div class="song" id="song2"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <input type="text" id="chepNhap" placeholder="Gõ lại câu bạn nghe được rồi nhấn Enter..." autocomplete="off">
      <div class="dk" style="margin-top:14px"><button class="nut" onclick="kiemTraChep()">✅ Kiểm tra</button>
      <button class="nut phu2" onclick="cauChep(1)">Câu tiếp ➜</button></div>
      <div id="chepKq" style="margin-top:12px"></div>
    </div>
  </div>
</section>

<!-- ===================== LUYỆN NÓI ===================== -->
<section class="trang" id="noi">
  <h2 class="tt">🎤 Luyện nói tiếng Anh</h2><p class="phu">Nghe mẫu → bấm micro → đọc to. Máy sẽ chấm điểm và tô màu từng từ.</p>
  <div class="bao an" id="noiBao">⚠️ Trình duyệt này chưa hỗ trợ nhận diện giọng nói. Hãy mở web bằng <b>Google Chrome</b> hoặc <b>Microsoft Edge</b> (cần Internet và cho phép micro).</div>
  <div class="monTab" id="noiTab"></div>
  <div class="the" style="text-align:center">
    <span class="chip" id="noiSo"></span>
    <div class="cauNoi" id="cauNoi"></div>
    <div class="dk"><button class="nut phu2" onclick="noi(cauNoiHT)">🔊 Nghe mẫu</button>
    <button class="nut phu2" onclick="noi(cauNoiHT,0.6)">🐢 Nghe chậm</button></div>
    <button class="mic" id="mic" onclick="batMic()" style="margin-top:14px">🎙️</button>
    <p id="noiTrangThai" style="color:var(--mo)">Bấm micro và đọc to câu trên</p>
    <div id="noiKq"></div>
    <div class="dk" style="margin-top:10px"><button class="nut phu2" onclick="cauNoi(-1)">⬅ Câu trước</button>
    <button class="nut" onclick="cauNoi(1)">Câu tiếp ➜</button></div>
  </div>
  <div class="the" style="margin-top:18px"><h3 style="margin-top:0">💡 Mẹo luyện nói</h3>
  <ul style="line-height:1.8;margin:0"><li>Nghe mẫu 2–3 lần, chú ý trọng âm và ngữ điệu.</li>
  <li>Đọc to, rõ ràng, tốc độ vừa phải, đứng gần micro.</li>
  <li>Từ bị tô đỏ là từ máy chưa nghe rõ — hãy luyện riêng từ đó.</li>
  <li>Phát âm rõ âm cuối: /s/, /t/, /d/, /ed/.</li></ul></div>
</section>
</div>
<button id="chatNut" onclick="moChat()">🤖<span>Hỏi trợ lý AI</span></button>
<div id="chatHop" class="an">
  <div class="chatDau"><div class="av">🤖</div><div><b>Thầy Cô AI</b><small id="chatCheDo">Trợ lý học tập</small></div>
  <button onclick="xoaChat()" title="Cuộc trò chuyện mới" style="margin-left:auto">🗑</button><button onclick="dongChat()" style="margin-left:6px">✕</button></div>
  <div id="chatThan"></div>
  <div id="chatGoiY"></div>
  <form id="chatForm"><textarea id="chatNhap" rows="1" placeholder="Hỏi bài Toán, Văn, Anh... (Enter để gửi)"></textarea><button type="submit">➤</button></form>
</div>
<footer>🎓 ÔnThi10 · Web ôn thi vào lớp 10 chạy bằng Python · Chúc bạn thi tốt!</footer>

<script>
const NGAY_THI = "__NGAY_THI__";
const $ = id => document.getElementById(id);
const api = async (u,o) => (await fetch(u, Object.assign({cache:'no-store'}, o||{}))).json();
const MAU = {toan:'#e0e7ff', van:'#fce7f3', anh:'#d1fae5'};
function luu(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function doc(k,md){try{const v=JSON.parse(localStorage.getItem(k));return v??md}catch(e){return md}}

/* ---------- điều hướng ---------- */
document.querySelectorAll('.tab[data-t]').forEach(b=>b.onclick=()=>moTab(b.dataset.t));
function moTab(t,mon){
  document.querySelectorAll('.tab[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
  document.querySelectorAll('.trang').forEach(s=>s.classList.toggle('on',s.id===t));
  if(t==='lythuyet'&&mon) chonMonLT(mon);
  if(t==='home') capNhatTK();
  speechSynthesis.cancel(); scrollTo({top:0,behavior:'smooth'});
}

/* ---------- đếm ngược ---------- */
function demNguoc(){
  let s=Math.max(0,(new Date(NGAY_THI+'T07:00:00')-new Date())/1000);
  const d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60),g=Math.floor(s%60);
  $('demNguoc').innerHTML=`<div><b>${d}</b><span>ngày</span></div><div><b>${h}</b><span>giờ</span></div><div><b>${m}</b><span>phút</span></div><div><b>${g}</b><span>giây</span></div><div style="text-align:left;background:none"><span>đến kỳ thi<br>${NGAY_THI.split('-').reverse().join('/')}</span></div>`;
}
setInterval(demNguoc,1000); demNguoc();

/* ---------- thống kê & lịch sử ---------- */
function capNhatTK(){
  const ls=doc('ls10',[]);
  $('tkBai').textContent=ls.length;
  $('tkTB').textContent=ls.length?(ls.reduce((a,x)=>a+x.diem,0)/ls.length).toFixed(1):0;
  $('tkCao').textContent=ls.length?Math.max(...ls.map(x=>x.diem)):0;
  $('tkNoi').textContent=doc('soNoi',0);
  if(ls.length) $('lichSu').innerHTML='<table class="bang"><tr><th>Môn</th><th>Điểm</th><th>Thời gian</th></tr>'+
    ls.slice(0,10).map(x=>`<tr><td>${x.mon}</td><td><b style="color:${x.diem>=8?'#10b981':x.diem>=5?'#f59e0b':'#ef4444'}">${x.diem}</b></td><td>${x.luc}</td></tr>`).join('')+'</table>';
}

/* ================= LÝ THUYẾT ================= */
let LT={}, monLT='toan', dsLT=[];
const TENMON={toan:'📐 Toán',van:'📖 Ngữ văn',anh:'🇬🇧 Tiếng Anh'};
async function taiLT(){
  LT=await api('/api/lythuyet');
  $('ltTab').innerHTML=Object.keys(LT).map(k=>`<button class="nut phu2" data-m="${k}" onclick="chonMonLT('${k}')">${TENMON[k]}</button>`).join('');
  chonMonLT('toan');
}
function chonMonLT(m){
  monLT=m; $('ltTim').value='';
  document.querySelectorAll('#ltTab .nut').forEach(b=>b.classList.toggle('phu2',b.dataset.m!==m));
  veLT();
}
function veLT(){
  const q=$('ltTim').value.toLowerCase();
  const ds=dsLT=(LT[monLT]||[]).filter(x=>!q||(x.ten+x.noi_dung).toLowerCase().includes(q));
  $('ltDs').innerHTML=ds.length?ds.map((x,i)=>`<div class="the acc ${i===0&&!q?'mo':''}">
    <button onclick="this.parentElement.classList.toggle('mo')"><span class="so">${i+1}</span>${x.ten}<span class="mt">▼</span></button>
    <div class="nd">${x.noi_dung}<button class="nut phu2 nho" onclick="hoiLT(${i})">🤖 Hỏi AI thêm về chuyên đề này</button></div></div>`).join(''):'<p class="phu">Không tìm thấy chuyên đề phù hợp.</p>';
}
$('ltTim').oninput=veLT;

/* ================= LUYỆN ĐỀ ================= */
let monHT=null, de=[], dongHo=null, conLai=0, kqCuoi=[];
async function taiMon(){
  const ds=await api('/api/mon');
  $('dsMon').innerHTML=ds.map(m=>`<div class="the mon" onclick="batDau('${m.ma}')">
    <div class="ic" style="background:${MAU[m.ma]}">${m.icon}</div><h3>${m.ten}</h3>
    <p>${m.so_cau} câu · ${m.thoi_gian} phút</p><br><span class="chip">Bắt đầu làm bài →</span></div>`).join('');
}
function veChonDe(){clearInterval(dongHo);['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deChon'))}
function resetCauDaLam(){
  if(!monHT)return;
  luu('da_'+monHT,[]);
  batDau(monHT);
}
async function batDau(ma){
  clearInterval(dongHo);
  monHT=ma;
  const rawDa=doc('da_'+ma,[]);
  const da=Array.isArray(rawDa)?rawDa.filter(n=>Number.isInteger(n)&&n>=0):[];
  const d=await api('/api/de/'+ma+'?da='+da.join(',')+'&_='+Date.now());
  de=d.cau||[];
  const ids=de.map(c=>c.id);
  luu('da_'+ma, d.het_vong ? ids : [...new Set(da.concat(ids))]);
  const nhanVong = d.het_vong ? ' · vòng mới' : ` · còn ${d.con_lai} câu chưa làm`;
  $('tenMon').textContent=d.icon+' '+d.ten+nhanVong;
  $('dsCau').innerHTML=de.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="c${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dsCau input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));
    tienDo();});
  tienDo();
  conLai=d.thoi_gian*60; gio();
  dongHo=setInterval(()=>{conLai--;gio();if(conLai<=0){nopBai();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deLam')); scrollTo(0,0);
}
function tienDo(){const n=document.querySelectorAll('#dsCau input:checked').length;
  $('tienDo').style.width=(de.length?(n/de.length*100):0)+'%'; $('daLam').textContent=`${n}/${de.length} câu`}
function gio(){const m=Math.floor(conLai/60),s=conLai%60;$('gio').textContent=`⏰ ${m}:${String(s).padStart(2,'0')}`}
async function nopBai(){
  clearInterval(dongHo);
  const tl=de.map((c,i)=>{const r=document.querySelector(`input[name=c${i}]:checked`);return{id:c.id,chon:r?+r.value:-1}});
  const kq=await api('/api/cham',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mon:monHT,tra_loi:tl})});
  $('kqMon').textContent='Kết quả môn '+kq.ten;
  $('kqDiem').textContent=kq.diem;
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('kqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('kqDiem').style.color=mau;
  $('kqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('kqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}💡 ${c.giai}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const ls=doc('ls10',[]); ls.unshift({mon:kq.ten,diem:kq.diem,luc:new Date().toLocaleString('vi-VN')}); luu('ls10',ls.slice(0,50));
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deKq')); scrollTo(0,0);
  if(kq.diem>=8) phaoHoa();
}

/* ================= GIỌNG ĐỌC (Text-to-Speech) ================= */
let dsGiong=[];
function taiGiong(){
  dsGiong=speechSynthesis.getVoices().filter(v=>v.lang.startsWith('en'));
  $('giong').innerHTML=dsGiong.map((v,i)=>`<option value="${i}">${v.name} (${v.lang})</option>`).join('')||'<option>Mặc định</option>';
  const us=dsGiong.findIndex(v=>v.lang==='en-US'); if(us>=0)$('giong').value=us;
}
speechSynthesis.onvoiceschanged=taiGiong; taiGiong();
function noi(text,toc,songId,loaId){
  speechSynthesis.cancel();
  const u=new SpeechSynthesisUtterance(text);
  u.lang='en-US'; u.rate=toc||+$('tocDo').value;
  const v=dsGiong[+$('giong').value]; if(v)u.voice=v;
  if(songId){$(songId).classList.add('chay');$(loaId).classList.add('dang');
    u.onend=u.onerror=()=>{$(songId).classList.remove('chay');$(loaId).classList.remove('dang')}}
  speechSynthesis.speak(u);
}
function dungDoc(){speechSynthesis.cancel();['song1','song2'].forEach(x=>$(x).classList.remove('chay'));['loa1','loa2'].forEach(x=>$(x).classList.remove('dang'))}

/* ================= LUYỆN NGHE ================= */
let BN=[], CHEP=[], baiHT=0, chepHT=0;
async function taiNghe(){
  const d=await api('/api/nghe'); BN=d.bai; CHEP=d.chep;
  $('dsBaiNghe').innerHTML=BN.map((b,i)=>`<button class="nut phu2" data-i="${i}" onclick="chonBai(${i})">Bài ${i+1}: ${b.tieu_de}</button>`).join('');
  chonBai(0); cauChep(0);
}
function cheDoNghe(n){$('nghe1').classList.toggle('an',n!==1);$('nghe2').classList.toggle('an',n!==2);
  $('ngheTab1').classList.toggle('phu2',n!==1);$('ngheTab2').classList.toggle('phu2',n!==2);dungDoc()}
function chonBai(i){
  baiHT=i; dungDoc(); const b=BN[i];
  document.querySelectorAll('#dsBaiNghe .nut').forEach(x=>x.classList.toggle('phu2',+x.dataset.i!==i));
  $('ngheTen').textContent=b.tieu_de; $('ngheMuc').textContent='Mức độ: '+b.muc_do;
  $('loiBai').textContent=b.doan; $('loiBai').classList.add('an'); $('ngheKq').textContent='';
  $('ngheCau').innerHTML=b.cau.map((c,k)=>`<div class="the q"><h4>${k+1}. ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="n${k}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#ngheCau input').forEach(r=>r.onchange=()=>
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked)));
}
function docBai(){noi(BN[baiHT].doan,null,'song1','loa1')}
function hienLoi(){$('loiBai').classList.toggle('an')}
function chamNghe(){
  const b=BN[baiHT]; let d=0;
  b.cau.forEach((c,k)=>{
    const r=document.querySelector(`input[name=n${k}]:checked`), chon=r?+r.value:-1;
    if(chon===c.dap_an)d++;
    document.querySelectorAll(`input[name=n${k}]`).forEach((x,j)=>{const o=x.parentElement;o.classList.remove('chon');
      o.classList.toggle('dung',j===c.dap_an);o.classList.toggle('sai',j===chon&&chon!==c.dap_an)});
  });
  $('ngheKq').innerHTML=`🎯 Bạn đúng ${d}/${b.cau.length} câu ${d===b.cau.length?'— Tuyệt vời! 🎉':''}`;
  if(d===b.cau.length)phaoHoa();
}
function cauChep(buoc){
  chepHT=(chepHT+buoc+CHEP.length)%CHEP.length;
  $('chepSo').textContent=`Câu ${chepHT+1}/${CHEP.length}`; $('chepNhap').value=''; $('chepKq').innerHTML='';
}
function docChep(){noi(CHEP[chepHT],null,'song2','loa2')}
const chuan=s=>s.toLowerCase().replace(/[^a-z0-9' ]/g,' ').split(/\s+/).filter(Boolean);
function kiemTraChep(){
  const goc=CHEP[chepHT], a=chuan(goc), b=chuan($('chepNhap').value);
  const {khop,diem}=soSanh(a,b);
  $('chepKq').innerHTML=`<p><b>Đáp án:</b> ${a.map((w,i)=>`<span class="tu ${khop[i]?'d':'s'}">${w}</span>`).join('')}</p>
  <p style="font-size:20px;font-weight:700;color:${diem>=80?'#10b981':'#f59e0b'}">${diem}% chính xác ${diem===100?'🎉':''}</p>`;
  if(diem===100)phaoHoa();
}
$('chepNhap').addEventListener('keydown',e=>{if(e.key==='Enter')kiemTraChep()});

/* So khớp từ theo dãy con chung dài nhất (LCS) */
function soSanh(a,b){
  const n=a.length,m=b.length,L=Array.from({length:n+1},()=>Array(m+1).fill(0));
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=a[i]===b[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
  const khop=Array(n).fill(false);let i=0,j=0;
  while(i<n&&j<m){if(a[i]===b[j]){khop[i]=true;i++;j++}else if(L[i+1][j]>=L[i][j+1])i++;else j++}
  const dung=khop.filter(Boolean).length, thua=Math.max(0,m-dung);
  return {khop,diem:Math.max(0,Math.round((dung-thua*0.25)/n*100))};
}

/* ================= LUYỆN NÓI ================= */
let BNOI={}, nhomNoi='', iNoi=0, cauNoiHT='', nhanDien=null, dangGhi=false;
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
async function taiNoi(){
  BNOI=await api('/api/noi');
  $('noiTab').innerHTML=Object.keys(BNOI).map(k=>`<button class="nut phu2" data-k="${k}" onclick="chonNhom('${k}')">${k}</button>`).join('');
  chonNhom(Object.keys(BNOI)[0]);
  if(!SR){$('noiBao').classList.remove('an');$('mic').disabled=true;$('mic').style.opacity=.4}
}
function chonNhom(k){nhomNoi=k;iNoi=0;document.querySelectorAll('#noiTab .nut').forEach(b=>b.classList.toggle('phu2',b.dataset.k!==k));cauNoi(0)}
function cauNoi(buoc){
  const ds=BNOI[nhomNoi]; iNoi=(iNoi+buoc+ds.length)%ds.length; cauNoiHT=ds[iNoi];
  $('cauNoi').textContent=cauNoiHT; $('noiSo').textContent=`${nhomNoi} · ${iNoi+1}/${ds.length}`;
  $('noiKq').innerHTML=''; $('noiTrangThai').textContent='Bấm micro và đọc to câu trên';
}
function batMic(){
  if(!SR)return;
  if(dangGhi){nhanDien.stop();return}
  speechSynthesis.cancel();
  nhanDien=new SR(); nhanDien.lang='en-US'; nhanDien.interimResults=true; nhanDien.maxAlternatives=3;
  let ketQua='';
  nhanDien.onstart=()=>{dangGhi=true;$('mic').classList.add('ghi');$('mic').textContent='⏹';$('noiTrangThai').textContent='🔴 Đang nghe... hãy đọc to'};
  nhanDien.onresult=e=>{ketQua=[...e.results].map(r=>r[0].transcript).join(' ');$('noiTrangThai').textContent='🗣️ '+ketQua};
  nhanDien.onerror=e=>{$('noiTrangThai').textContent=e.error==='not-allowed'?'❌ Bạn chưa cho phép dùng micro.':e.error==='no-speech'?'🤔 Không nghe thấy gì, thử lại nhé.':'❌ Lỗi: '+e.error+' (cần Internet)'};
  nhanDien.onend=()=>{dangGhi=false;$('mic').classList.remove('ghi');$('mic').textContent='🎙️';if(ketQua)chamNoi(ketQua)};
  nhanDien.start();
}
function chamNoi(noiDuoc){
  const a=chuan(cauNoiHT), {khop,diem}=soSanh(a,chuan(noiDuoc));
  const mau=diem>=85?'#10b981':diem>=60?'#f59e0b':'#ef4444';
  $('noiKq').innerHTML=`<div class="vong" style="width:130px;height:130px;background:conic-gradient(${mau} ${diem*3.6}deg,#e2e8f0 0)">
    <div style="width:104px;height:104px;font-size:30px;color:${mau}">${diem}</div></div>
    <p>${a.map((w,i)=>`<span class="tu ${khop[i]?'d':'s'}">${w}</span>`).join('')}</p>
    <p style="font-weight:700;font-size:18px">${diem>=85?'Phát âm rất tốt! 🌟':diem>=60?'Khá ổn, luyện thêm các từ màu đỏ nhé 👍':'Hãy nghe mẫu và thử lại 💪'}</p>
    <p style="color:var(--mo)">Máy nghe được: "<i>${noiDuoc}</i>"</p>`;
  $('noiTrangThai').textContent='';
  luu('soNoi',doc('soNoi',0)+1);
  if(diem>=85)phaoHoa();
}

/* ================= PHÁO HOA ================= */
function phaoHoa(){
  const c=$('phao'),x=c.getContext('2d');c.width=innerWidth;c.height=innerHeight;
  const mau=['#6366f1','#ec4899','#10b981','#f59e0b','#8b5cf6','#06b6d4'];
  const ht=Array.from({length:160},()=>({x:innerWidth/2,y:innerHeight/3,vx:(Math.random()-.5)*16,vy:Math.random()*-14-3,
    r:Math.random()*6+3,m:mau[Math.floor(Math.random()*mau.length)],g:Math.random()*360}));
  let t=0;(function ve(){x.clearRect(0,0,c.width,c.height);
    ht.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.4;p.vx*=.99;p.g+=8;x.save();x.translate(p.x,p.y);x.rotate(p.g*Math.PI/180);
      x.fillStyle=p.m;x.fillRect(-p.r/2,-p.r/2,p.r,p.r*1.6);x.restore()});
    if(++t<130)requestAnimationFrame(ve);else x.clearRect(0,0,c.width,c.height)})();
}

/* ================= TRỢ LÝ AI ================= */
let lichSuChat=doc('chat10',[]), dangGui=false;
const GOI_Y=['Giải phương trình x² − 5x + 6 = 0','Hệ thức Vi-ét dùng để làm gì?','Dàn ý đoạn văn nghị luận 200 chữ',
  'Phân biệt hiện tại hoàn thành và quá khứ đơn','Lập kế hoạch ôn thi trong 1 tháng','Cách làm câu hỏi biện pháp tu từ'];
function md(t){
  let h=t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  h=h.replace(/```\w*\n?([\s\S]*?)```/g,(m,c)=>'<pre>'+c.replace(/\n/g,'\u0001')+'</pre>');
  h=h.replace(/`([^`\n]+)`/g,'<code>$1</code>').replace(/\*\*(.+?)\*\*/g,'<b>$1</b>')
     .replace(/(^|[^*\w])[*_]([^*_\n]+)[*_](?=[^*\w]|$)/g,'$1<i>$2</i>')
     .replace(/^#{1,6} (.+)$/gm,'<span class="h">$1</span>')
     .replace(/^\s*[-*•] (.+)$/gm,'<li>$1</li>').replace(/^\s*(\d+)\. (.+)$/gm,'<li style="list-style:none"><b>$1.</b> $2</li>');
  return h.replace(/\n/g,'<br>').replace(/<\/li><br>/g,'</li>').replace(/<\/span><br>/g,'</span>').replace(/\u0001/g,'\n');
}
function themTin(vai,noiDung,laHtml){
  const d=document.createElement('div'); d.className='tin '+(vai==='user'?'user':'bot');
  if(laHtml)d.innerHTML=noiDung; else if(vai==='user')d.textContent=noiDung; else d.innerHTML=md(noiDung);
  $('chatThan').appendChild(d); $('chatThan').scrollTop=$('chatThan').scrollHeight; return d;
}
function veChat(){
  $('chatThan').innerHTML='';
  themTin('bot','Chào bạn! 👋 Mình là **Thầy Cô AI**, trợ lý ôn thi vào lớp 10.\nBạn có thể hỏi mình:\n- 📐 Giải bài **Toán** từng bước\n- 📖 Lập dàn ý, góp ý bài **Ngữ văn**\n- 🇬🇧 Giải thích ngữ pháp, sửa câu **Tiếng Anh**\nHãy chọn gợi ý bên dưới hoặc gõ câu hỏi nhé!');
  lichSuChat.forEach(m=>themTin(m.role,m.content));
  $('chatGoiY').innerHTML=GOI_Y.map(g=>`<button type="button">${g}</button>`).join('');
  document.querySelectorAll('#chatGoiY button').forEach(b=>b.onclick=()=>guiChat(b.textContent));
}
async function capNhatCheDo(){
  try{const r=await api('/api/chat/trangthai');
    $('chatCheDo').textContent=r.che_do==='ai'?'🟢 Đang dùng AI':'🟡 Chế độ offline (chưa bật AI)';
    $('chatCheDo').title=r.ly_do;}catch(e){}
}
function moChat(){ $('chatHop').classList.remove('an'); $('chatNut').classList.add('an'); setTimeout(()=>$('chatNhap').focus(),100) }
function dongChat(){ $('chatHop').classList.add('an'); $('chatNut').classList.remove('an') }
function xoaChat(){ lichSuChat=[]; luu('chat10',[]); veChat() }
async function guiChat(text){
  text=(text||'').trim(); if(!text||dangGui)return;
  moChat(); themTin('user',text); lichSuChat.push({role:'user',content:text});
  dangGui=true; const cho=themTin('bot','<span class="go"><i></i><i></i><i></i></span>',true);
  try{
    const r=await api('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages:lichSuChat.slice(-20)})});
    cho.innerHTML=md(r.reply); lichSuChat.push({role:'assistant',content:r.reply});
    luu('chat10',lichSuChat.slice(-40));
  }catch(e){ cho.innerHTML='❌ Không kết nối được máy chủ. Hãy kiểm tra cửa sổ Python còn đang chạy không.'; lichSuChat.pop() }
  dangGui=false; $('chatThan').scrollTop=$('chatThan').scrollHeight;
}
$('chatForm').onsubmit=e=>{e.preventDefault();const t=$('chatNhap').value;$('chatNhap').value='';$('chatNhap').style.height='';guiChat(t)};
$('chatNhap').addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();$('chatForm').requestSubmit()}});
$('chatNhap').addEventListener('input',function(){this.style.height='';this.style.height=Math.min(this.scrollHeight,110)+'px'});
function hoiLT(i){const x=dsLT[i];guiChat(`Giảng giải thêm cho mình về chuyên đề "${x.ten}" (môn ${TENMON[monLT].slice(3)}), kèm ví dụ minh họa và 1 bài tập tự luyện.`)}
function hoiCau(i){
  const c=kqCuoi[i], L='ABCD';
  guiChat(`Giải thích giúp mình câu này:\n"${c.hoi}"\n`+c.lua_chon.map((l,j)=>`${L[j]}. ${l}`).join('\n')+
    `\nMình ${c.chon===-1?'chưa chọn':'đã chọn '+L[c.chon]}, đáp án đúng là ${L[c.dap_an]}. Vì sao vậy?`);
}
veChat(); capNhatCheDo();

taiLT(); taiMon(); taiNghe(); taiNoi(); capNhatTK();
</script></body></html>"""

SO_CAU = 10  # số câu mỗi đề


def loai_cau_trung():
    for mon in CAU_HOI.values():
        thay, ds = set(), []
        for c in mon["cau"]:
            khoa = (c["hoi"].strip(), tuple(c["lua_chon"]))
            if khoa not in thay:
                thay.add(khoa)
                ds.append(c)
        mon["cau"] = ds


loai_cau_trung()


class XuLy(BaseHTTPRequestHandler):
    def gui(self, noi_dung, loai="application/json", ma=200):
        data = noi_dung.encode("utf-8")
        self.send_response(ma)
        self.send_header("Content-Type", loai + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def gui_json(self, obj, ma=200):
        self.gui(json.dumps(obj, ensure_ascii=False), ma=ma)

    def do_GET(self):
        p = urlparse(self.path).path
        if p in ("/", "/index.html"):
            self.gui(HTML.replace("__NGAY_THI__", NGAY_THI), "text/html")
        elif p == "/api/lythuyet":
            self.gui_json(LY_THUYET)
        elif p == "/api/nghe":
            self.gui_json({"bai": BAI_NGHE, "chep": NGHE_CHEP})
        elif p == "/api/noi":
            self.gui_json(BAI_NOI)
        elif p == "/api/chat/trangthai":
            duoc, ly_do = co_ai()
            self.gui_json({"che_do": "ai" if duoc else "offline", "ly_do": ly_do})
        elif p == "/api/mon":
            self.gui_json([{"ma": k, "ten": v["ten"], "icon": v["icon"],
                            "so_cau": min(SO_CAU, len(v["cau"])), "thoi_gian": v["thoi_gian"]}
                           for k, v in CAU_HOI.items()])
        elif p.startswith("/api/de/"):
            ma = p.split("/")[-1]
            if ma not in CAU_HOI:
                return self.gui_json({"loi": "Không có môn này"}, 404)
            mon = CAU_HOI[ma]
            tong = len(mon["cau"])
            if tong == 0:
                return self.gui_json({"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"],
                                      "cau": [], "het_vong": True, "con_lai": 0})
            so_lay = min(SO_CAU, tong)
            qs = parse_qs(urlparse(self.path).query)
            da_ra = {int(x) for x in qs.get("da", [""])[0].split(",")
                     if x.isdigit() and 0 <= int(x) < tong}
            chua = [i for i in range(tong) if i not in da_ra]
            random.shuffle(chua)
            het_vong = len(chua) < so_lay
            if het_vong:
                cu = [i for i in range(tong) if i not in set(chua)]
                random.shuffle(cu)
                chon = chua + cu[:so_lay - len(chua)]
                con_lai = max(0, tong - so_lay)
            else:
                chon = chua[:so_lay]
                con_lai = len(chua) - so_lay
            random.shuffle(chon)
            cau = [{"id": i, "hoi": mon["cau"][i]["hoi"], "lua_chon": mon["cau"][i]["lua_chon"]} for i in chon]
            self.gui_json({"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"],
                           "cau": cau, "het_vong": het_vong, "con_lai": con_lai})
        else:
            self.gui_json({"loi": "Không tìm thấy"}, 404)

    def do_POST(self):
        do_dai = int(self.headers.get("Content-Length", 0))
        try:
            du_lieu = json.loads(self.rfile.read(do_dai).decode("utf-8"))
        except ValueError:
            return self.gui_json({"loi": "Dữ liệu không hợp lệ"}, 400)
        if self.path == "/api/chat":
            return self.gui_json(xu_ly_chat(du_lieu))
        if self.path != "/api/cham":
            return self.gui_json({"loi": "Không tìm thấy"}, 404)
        mon = CAU_HOI.get(du_lieu.get("mon"))
        if not mon:
            return self.gui_json({"loi": "Không có môn này"}, 400)
        dung, chi_tiet = 0, []
        ds_cau = mon["cau"]
        for tl in du_lieu.get("tra_loi", []):
            if not isinstance(tl, dict):
                continue
            try:
                idx = int(tl.get("id", -1))
                chon = int(tl.get("chon", -1))
            except (TypeError, ValueError):
                continue
            if idx < 0 or idx >= len(ds_cau):
                continue
            c = ds_cau[idx]
            if chon == c["dap_an"]:
                dung += 1
            chi_tiet.append({**c, "chon": chon})
        tong = len(chi_tiet) or 1
        self.gui_json({"ten": mon["ten"], "dung": dung, "tong": tong,
                       "diem": round(dung / tong * 10, 1), "chi_tiet": chi_tiet})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    import mo_rong
    mo_rong.gan_vao(globals())
    try:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    may_chu = None
    for cong in range(PORT, PORT + 20):
        try:
            may_chu = ThreadingHTTPServer(("0.0.0.0", cong), XuLy)
            break
        except OSError:
            print(f"  ⚠️ Cổng {cong} đang bị chương trình khác dùng, thử cổng {cong + 1}...")
    if may_chu is None:
        raise SystemExit("Không tìm được cổng trống. Hãy tắt các chương trình Python đang chạy rồi thử lại.")
    url = f"http://localhost:{cong}"
    print("=" * 56)
    print("  🎓 WEB ÔN THI VÀO LỚP 10 ĐANG CHẠY")
    print(f"  👉 Mở trình duyệt tại: {url}")
    print("  🎤 Luyện nói: dùng Chrome/Edge và cho phép micro")
    _duoc, _ly_do = co_ai()
    print("  🤖 Trợ lý AI: " + ("BẬT - " + MODEL_AI if _duoc else "OFFLINE - " + _ly_do))
    print("  ⛔ Nhấn Ctrl + C để dừng")
    print("=" * 56)
    threading.Timer(1, lambda: webbrowser.open(url)).start()
    try:
        may_chu.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng web.")