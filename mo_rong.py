# -*- coding: utf-8 -*-
"""
==============================================================
  mo_rong.py  —  PHẦN MỞ RỘNG cho web ôn thi vào 10 (thi_vao_10.py)
--------------------------------------------------------------
  Thêm 4 tính năng mà KHÔNG cần sửa file chính:
   1. 🔐 Đăng ký / đăng nhập + liên kết tài khoản Google
      (tiến trình học được lưu theo tài khoản, đăng nhập máy khác vẫn thấy)
   2. 📒 Bảng động từ bất quy tắc (tra cứu, nghe, che cột, kiểm tra nhanh)
   3. 📘 Chia câu hỏi theo Học kì 1 / Học kì 2 / Cả năm (Luyện đề + Lý thuyết)
   4. 🏆 Mục Đề thi: giữa kì, cuối kì, tuyển sinh 10 (và nạp đề thật từ thư mục de_thi)

  CÁCH DÙNG (làm 1 lần):
   • Đặt file này CẠNH thi_vao_10.py (cùng thư mục).
   • Mở thi_vao_10.py, tìm dòng   if __name__ == "__main__":   (gần cuối file),
     rồi dán 2 dòng sau NGAY PHÍA TRÊN nó:
            import mo_rong
            mo_rong.gan_vao(globals())
   • Chạy như bình thường:   python thi_vao_10.py

  Đăng nhập Google (tùy chọn): điền GOOGLE_CLIENT_ID ở phần CẤU HÌNH bên dưới.
  Hướng dẫn lấy Client ID có sẵn ngay trên màn hình đăng nhập của web.
==============================================================
"""
import hashlib
import hmac
import html
import io
import json
import os
import random
import re
import secrets
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse, parse_qs, quote, unquote

# ==============================================================
# CẤU HÌNH — sửa ở đây
# ==============================================================
GOOGLE_CLIENT_ID = "29781379182-ejluhfjhnus4hnc7ujoj33cqe6lkm4i9.apps.googleusercontent.com"         # Dán "Client ID" của Google vào giữa hai dấu ngoặc kép (hoặc đặt biến môi trường GOOGLE_CLIENT_ID)
YEU_CAU_DANG_NHAP_AI = True   # True = phải đăng nhập mới được hỏi trợ lý AI (tránh người lạ dùng hết hạn mức khóa API của bạn)
GIOI_HAN_AI_MOI_GIO = 40      # Số tin nhắn AI tối đa mỗi tài khoản được gửi trong 1 giờ
SO_DE_MOI_LOAI = 3            # Mỗi loại đề (giữa kì, cuối kì...) của mỗi môn có bao nhiêu đề ôn luyện

DUONG_DAN = os.path.dirname(os.path.abspath(__file__))
FILE_TAI_KHOAN = os.path.join(DUONG_DAN, "tai_khoan.json")   # KHÔNG chia sẻ file này cho người khác
THU_MUC_DE_THI = os.path.join(DUONG_DAN, "de_thi")
THOI_HAN_PHIEN = 30 * 24 * 3600
KHOA_DONG_BO = ("ls10", "soNoi", "da_toan", "da_van", "da_anh", "chat10", "dt_best", "dongtu")


def google_client_id():
    return GOOGLE_CLIENT_ID or os.environ.get("GOOGLE_CLIENT_ID", "")


# ==============================================================
# 1. ĐỘNG TỪ BẤT QUY TẮC   (V1 | V2 | V3 | nghĩa)
# ==============================================================
_DONG_TU_TXT = """
arise|arose|arisen|xuất hiện, nảy sinh
awake|awoke|awoken|thức tỉnh, đánh thức
be|was/were|been|thì, là, ở, được
bear|bore|borne|chịu đựng, mang, sinh (con)
beat|beat|beaten|đánh, đập, đánh bại
become|became|become|trở nên, trở thành
begin|began|begun|bắt đầu
bend|bent|bent|uốn cong, cúi xuống
bet|bet|bet|đặt cược
bid|bid|bid|đặt giá, trả giá
bind|bound|bound|buộc, trói, ràng buộc
bite|bit|bitten|cắn
bleed|bled|bled|chảy máu
blow|blew|blown|thổi
break|broke|broken|làm vỡ, phá vỡ, làm hỏng
breed|bred|bred|nuôi, gây giống
bring|brought|brought|mang đến
broadcast|broadcast|broadcast|phát sóng
build|built|built|xây dựng
burn|burnt/burned|burnt/burned|đốt cháy
burst|burst|burst|nổ tung, vỡ
buy|bought|bought|mua
cast|cast|cast|ném, đúc, phân vai
catch|caught|caught|bắt, chụp, đón
choose|chose|chosen|chọn, lựa chọn
cling|clung|clung|bám chặt
come|came|come|đến
cost|cost|cost|có giá, tốn
creep|crept|crept|bò, trườn
cut|cut|cut|cắt
deal|dealt|dealt|giải quyết, xử lý
dig|dug|dug|đào
do|did|done|làm
draw|drew|drawn|vẽ, kéo
dream|dreamt/dreamed|dreamt/dreamed|mơ
drink|drank|drunk|uống
drive|drove|driven|lái xe
eat|ate|eaten|ăn
fall|fell|fallen|ngã, rơi, giảm
feed|fed|fed|cho ăn
feel|felt|felt|cảm thấy
fight|fought|fought|chiến đấu
find|found|found|tìm thấy
flee|fled|fled|chạy trốn
fly|flew|flown|bay
forbid|forbade|forbidden|cấm
forecast|forecast|forecast|dự báo
foresee|foresaw|foreseen|thấy trước, dự đoán
forget|forgot|forgotten|quên
forgive|forgave|forgiven|tha thứ
freeze|froze|frozen|đóng băng
get|got|got/gotten|nhận được, trở nên
give|gave|given|cho, tặng
go|went|gone|đi
grind|ground|ground|xay, nghiền
grow|grew|grown|mọc, lớn lên, trồng
hang|hung|hung|treo, móc
have|had|had|có
hear|heard|heard|nghe
hide|hid|hidden|giấu, trốn
hit|hit|hit|đánh, va vào
hold|held|held|cầm, nắm, tổ chức
hurt|hurt|hurt|làm đau, bị thương
keep|kept|kept|giữ
kneel|knelt|knelt|quỳ
know|knew|known|biết
lay|laid|laid|đặt, để, đẻ (trứng)
lead|led|led|dẫn đầu, dẫn dắt
lean|leant/leaned|leant/leaned|dựa, nghiêng
leap|leapt/leaped|leapt/leaped|nhảy vọt
learn|learnt/learned|learnt/learned|học
leave|left|left|rời đi, để lại
lend|lent|lent|cho mượn
let|let|let|cho phép, để cho
lie|lay|lain|nằm
light|lit|lit|thắp sáng, châm lửa
lose|lost|lost|mất, thua
make|made|made|làm, chế tạo
mean|meant|meant|có nghĩa là
meet|met|met|gặp
mistake|mistook|mistaken|nhầm lẫn
overcome|overcame|overcome|vượt qua
overtake|overtook|overtaken|vượt, bắt kịp
oversleep|overslept|overslept|ngủ quên
pay|paid|paid|trả tiền
prove|proved|proven/proved|chứng minh
put|put|put|đặt, để
quit|quit|quit|bỏ, từ bỏ
read|read|read|đọc (V2, V3 viết giống V1 nhưng đọc là /red/)
redo|redid|redone|làm lại
rewrite|rewrote|rewritten|viết lại
ride|rode|ridden|cưỡi, đi (xe đạp, xe máy)
ring|rang|rung|rung chuông, gọi điện
rise|rose|risen|mọc, tăng lên
run|ran|run|chạy
say|said|said|nói
see|saw|seen|nhìn thấy
seek|sought|sought|tìm kiếm
sell|sold|sold|bán
send|sent|sent|gửi
set|set|set|đặt, thiết lập
sew|sewed|sewn/sewed|may vá
shake|shook|shaken|lắc, rung
shed|shed|shed|rụng, rơi, đổ (nước mắt)
shine|shone|shone|chiếu sáng
shoot|shot|shot|bắn, sút
show|showed|shown/showed|chỉ, cho xem
shrink|shrank|shrunk|co lại
shut|shut|shut|đóng
sing|sang|sung|hát
sink|sank|sunk|chìm
sit|sat|sat|ngồi
sleep|slept|slept|ngủ
slide|slid|slid|trượt
smell|smelt/smelled|smelt/smelled|ngửi, có mùi
speak|spoke|spoken|nói
speed|sped|sped|tăng tốc, chạy nhanh
spell|spelt/spelled|spelt/spelled|đánh vần
spend|spent|spent|tiêu, dành (thời gian)
spill|spilt/spilled|spilt/spilled|làm đổ, tràn
spin|spun|spun|quay, xoay
spit|spat|spat|nhổ
split|split|split|chia, tách
spoil|spoilt/spoiled|spoilt/spoiled|làm hỏng, chiều hư
spread|spread|spread|lan truyền
spring|sprang|sprung|nhảy, bật
stand|stood|stood|đứng
steal|stole|stolen|ăn trộm
stick|stuck|stuck|dán, dính
sting|stung|stung|đốt, chích
strike|struck|struck|đánh, đình công
strive|strove|striven|cố gắng, nỗ lực
swear|swore|sworn|thề, chửi thề
sweep|swept|swept|quét
swim|swam|swum|bơi
swing|swung|swung|đu đưa
take|took|taken|lấy, mang, mất (thời gian)
teach|taught|taught|dạy
tear|tore|torn|xé, rách
tell|told|told|kể, bảo
think|thought|thought|nghĩ
throw|threw|thrown|ném
understand|understood|understood|hiểu
undertake|undertook|undertaken|đảm nhận
undo|undid|undone|tháo, hủy bỏ
upset|upset|upset|làm buồn, làm đổ
wake|woke|woken|thức dậy, đánh thức
wear|wore|worn|mặc, đeo
weave|wove|woven|dệt
weep|wept|wept|khóc
win|won|won|thắng
wind|wound|wound|quấn, lên dây
withdraw|withdrew|withdrawn|rút (tiền), rút lui
withstand|withstood|withstood|chịu đựng, chống lại
write|wrote|written|viết
abide|abode/abided|abode/abided|tuân thủ, trụ lại
alight|alit/alighted|alit/alighted|đáp xuống, bước xuống
babysit|babysat|babysat|trông trẻ
backslide|backslid|backslidden/backslid|sa ngã, quay lại thói xấu
befall|befell|befallen|xảy đến (thường là điều xấu)
beget|begot/begat|begotten/begot|sinh ra, gây ra
behold|beheld|beheld|ngắm nhìn, chiêm ngưỡng
bereave|bereft/bereaved|bereft/bereaved|làm mất mát, tước đoạt
beseech|besought/beseeched|besought/beseeched|khẩn cầu, nài nỉ
beset|beset|beset|vây quanh, quấy rầy
bespeak|bespoke|bespoken|chứng tỏ, đặt trước
bestride|bestrode|bestridden|cưỡi, bước qua
betake|betook|betaken|đi đến, tìm đến
bethink|bethought|bethought|nghĩ ra, nhớ ra
bide|bode/bided|bided|chờ đợi, ở lại
blend|blended/blent|blended/blent|pha trộn, hòa quyện
bless|blessed/blest|blessed/blest|ban phước, phù hộ
browbeat|browbeat|browbeaten|hăm dọa, bắt nạt
bust|busted/bust|busted/bust|phá sản, làm vỡ, bắt giữ
chide|chid/chided|chidden/chid/chided|mắng, trách mắng
clap|clapped/clapt|clapped/clapt|vỗ tay
cleave|cleft/clove/cleaved|cleft/cloven/cleaved|chẻ, bổ, gắn bó
clothe|clad/clothed|clad/clothed|mặc quần áo, bao phủ
countersink|countersank|countersunk|khoan lỗ loe
crow|crowed/crew|crowed|gáy (gà trống), reo hò
dare|dared/durst|dared|dám
disprove|disproved|disproved/disproven|bác bỏ, chứng minh sai
dive|dove/dived|dived/dove|lặn, lao xuống
dwell|dwelt/dwelled|dwelt/dwelled|ngụ, cư trú, suy ngẫm
fit|fit/fitted|fit/fitted|vừa vặn, lắp vừa
fling|flung|flung|quăng, ném mạnh
forbear|forbore|forborne|nhịn, kiềm chế
forego|forewent|foregone|bỏ qua, từ bỏ (trước)
foretell|foretold|foretold|tiên đoán, báo trước
forsake|forsook|forsaken|từ bỏ, ruồng bỏ
forswear|forswore|forsworn|thề bỏ, chối bỏ
frostbite|frostbit|frostbitten|bỏng lạnh, tê cóng
gainsay|gainsaid|gainsaid|phủ nhận, cãi lại
gild|gilded/gilt|gilded/gilt|mạ vàng
gird|girt/girded|girt/girded|thắt lưng, chuẩn bị
grave|graved|graven/graved|khắc, chạm khắc
hamstring|hamstrung|hamstrung|làm tê liệt, làm suy yếu
heave|heaved/hove|heaved/hove|nâng lên, thở dài, nôn
hew|hewed|hewn/hewed|đẽo, chặt, bổ
hoist|hoisted/hoist|hoisted/hoist|kéo lên, nâng lên
inlay|inlaid|inlaid|khảm, dát
input|input/inputted|input/inputted|nhập dữ liệu
inset|inset|inset|ghép vào, khảm vào
interbreed|interbred|interbred|lai giống
intercast|intercast|intercast|đúc xen kẽ
intercut|intercut|intercut|cắt xen kẽ
interlay|interlaid|interlaid|xếp xen kẽ
interplead|interpled/interpleaded|interpled/interpleaded|tranh tụng quyền sở hữu
interset|interset|interset|đặt xen kẽ
interweave|interwove/interweaved|interwoven/interweaved|đan xen, dệt xen
inweave|inwove/inweaved|inwoven/inweaved|dệt vào
ken|kenned/kent|kenned/kent|biết, nhận ra
knit|knit/knitted|knit/knitted|đan len, gắn kết
lade|laded|laden/laded|chất hàng, bốc hàng
lip-read|lip-read|lip-read|đọc khẩu hình
misbecome|misbecame|misbecome|không thích hợp, không xứng
miscast|miscast|miscast|chọn nhầm diễn viên
misdeal|misdealt|misdealt|chia bài sai
misdo|misdid|misdone|làm sai, làm hỏng
misfeed|misfed|misfed|cấp liệu sai
misgive|misgave|misgiven|làm lo ngại, nghi ngờ
mishit|mishit|mishit|đánh trượt, đánh hỏng
mislay|mislaid|mislaid|để lạc, để quên chỗ
mislead|misled|misled|làm lạc đường, lừa dối
misread|misread|misread|đọc sai, hiểu sai
missend|missent|missent|gửi nhầm
misset|misset|misset|đặt sai
misspeak|misspoke|misspoken|nói nhầm, lỡ lời
misspend|misspent|misspent|tiêu phí, lãng phí
misteach|mistaught|mistaught|dạy sai
mistell|mistold|mistold|kể sai
misthink|misthought|misthought|nghĩ sai
misunderstand|misunderstood|misunderstood|hiểu lầm
miswear|miswore|misworn|mặc sai cách, dùng mau hỏng
miswed|miswed/miswedded|miswed/miswedded|kết hôn không môn đăng hộ đối
miswrite|miswrote|miswritten|viết sai
mow|mowed|mown/mowed|cắt cỏ, gặt
outbid|outbid|outbid|trả giá cao hơn
outbreed|outbred|outbred|lai xa
outdo|outdid|outdone|làm giỏi hơn, vượt trội
outdraw|outdrew|outdrawn|rút nhanh hơn, thu hút hơn
outdrink|outdrank|outdrunk|uống nhiều hơn
outdrive|outdrove|outdriven|lái xe xa/nhanh hơn
outfight|outfought|outfought|chiến đấu giỏi hơn
outfly|outflew|outflown|bay xa/nhanh hơn
outgrow|outgrew|outgrown|lớn vượt, không còn vừa
outlay|outlaid|outlaid|chi tiền, đầu tư
outleap|outleapt/outleaped|outleapt/outleaped|nhảy xa/cao hơn
outlie|outlied|outlied|nói dối giỏi hơn
output|output/outputted|output/outputted|xuất dữ liệu, sản lượng
outride| outrode|outridden|cưỡi giỏi/nhanh hơn
outrun|outran|outrun|chạy nhanh hơn, vượt qua
outsell|outsold|outsold|bán chạy hơn
outshine|outshone|outshone|tỏa sáng hơn, lu mờ
outshoot|outshot|outshot|bắn/sút giỏi hơn
outsing|outsang|outsung|hát hay hơn
outsit|outsat|outsat|ngồi lâu hơn
outsleep|outslept|outslept|ngủ lâu hơn
outslide|outslid|outslid|trượt xa/nhanh hơn
outsmell|outsmelt/outsmelled|outsmelt/outsmelled|đánh hơi giỏi hơn
outspeak|outspoke|outspoken|nói nhiều/thẳng thắn hơn
outspeed|outsped|outsped|chạy nhanh hơn
outspend|outspent|outspent|chi tiêu nhiều hơn
outspin|outspun|outspun|quay nhanh hơn
outspring|outsprang|outsprung|nhảy nhanh hơn
outstand|outstood|outstood|nổi bật, tồn tại lâu hơn
outswear|outswore|outsworn|thề/chửi nhiều hơn
outswim|outswam|outswum|bơi nhanh hơn
outtake|outtook|outtaken|lấy ra, cảnh quay cắt
outtell|outtold|outtold|kể nhiều hơn
outthink|outthought|outthought|nghĩ thông minh hơn
outthrow|outhrew|outthrown|ném xa/mạnh hơn
outwear|outwore|outworn|bền hơn, làm mòn
outwind|outwound|outwound|quấn nhanh hơn
outwrite|outwrote|outwritten|viết nhiều/hay hơn
overbear|overbore|overborne|đè bẹp, lấn át
overbid|overbid|overbid|trả giá quá cao
overblow|overblew|overblown|thổi quá mạnh, thổi phồng
overbuild|overbuilt|overbuilt|xây dựng quá mức
overburn|overburnt/overburned|overburnt/overburned|đốt quá kỹ
overbuy|overbought|overbought|mua quá nhiều
overcast|overcast|overcast|u ám, vắt sổ
overcut|overcut|overcut|cắt quá nhiều
overdo|overdid|overdone|làm quá mức
overdraw|overdrew|overdrawn|rút quá số dư, vẽ quá mức
overdrink|overdrank|overdrunk|uống quá nhiều
overdrive|overdrove|overdriven|chạy quá tốc độ
overeat|overate|overeaten|ăn quá nhiều
overfall|overfell|overfallen|thác nước, tràn qua
overfeed|overfed|overfed|cho ăn quá nhiều
overfly|overflew|overflown|bay qua
overgrow|overgrew|overgrown|mọc um tùm, phát triển quá mức
overhang|overhung|overhung|nhô ra, treo lơ lửng
overhear|overheard|overheard|nghe lỏm, tình cờ nghe được
overlade|overladed|overladen|chất hàng quá nặng
overlay|overlaid|overlaid|phủ lên, lát lên
overleap|overleapt/overleaped|overleapt/overleaped|nhảy qua
overlie|overlay|overlain|nằm đè lên
overpay|overpaid|overpaid|trả quá nhiều tiền
override|overrode|overridden|bác bỏ, ghi đè, lấn át
overrun|overran|overrun|tràn ngập, chạy quá giới hạn
oversee|oversaw|overseen|giám sát, trông coi
oversell|oversold|oversold|bán quá số lượng có
overset|overset|overset|làm đảo lộn, làm đổ
oversew|oversewed|oversewn/oversewed|khâu vắt sổ
overshoot|overshot|overshot|vượt quá mục tiêu
overspend|overspent|overspent|chi tiêu vượt mức
overspread|overspread|overspread|trải rộng, phủ khắp
overthrow|overthrew|overthrown|lật đổ
overwind|overwound|overwound|lên dây cót quá chặt
overwrite|overwrote|overwritten|ghi đè
partake|partook|partaken|tham gia, chia sẻ
plead|pleaded/pled|pleaded/pled|biện hộ, nài nỉ
prebuild|prebuilt|prebuilt|xây dựng sẵn
predo|predid|predone|làm trước
premake|premade|premade|chế tạo sẵn
prepay|prepaid|prepaid|trả trước
preset|preset|preset|cài đặt trước
preshrink|preshrank|preshrunk|xử lý chống co rút
presplit|presplit|presplit|tách trước
proofread|proofread|proofread|đọc soát lỗi (bản in)
quick-freeze|quick-froze|quick-frozen|cấp đông nhanh
reawake|reawoke|reawaken|thức tỉnh lại
rebid|rebid|rebid|trả giá lại
rebind|rebound|rebound|đóng lại sách, buộc lại
rebroadcast|rebroadcast/rebroadcasted|rebroadcast/rebroadcasted|phát lại
rebuild|rebuilt|rebuilt|xây dựng lại
recast|recast|recast|đúc lại, phân vai lại
recut|recut|recut|cắt lại
redeal|redealt|redealt|chia lại (bài)
redraw|redrew|redrawn|vẽ lại
reeve|rove/reeved|rove/reeved|luồn dây qua lỗ
refall|refell|refallen|ngã lại, giảm lại
refit|refit/refitted|refit/refitted|trang bị lại, sửa lại
regrind|reground|reground|xay lại, mài lại
regrow|regrew|regrown|mọc lại
rehang|rehung|rehung|treo lại
rehear|reheard|reheard|nghe lại, xét xử lại
reknit|reknit/reknitted|reknit/reknitted|đan lại
relay|relaid|relaid|đặt lại, truyền lại
relearn|relearnt/relearned|relearnt/relearned|học lại
relight|relit/relighted|relit/relighted|thắp sáng lại
remake|remade|remade|làm lại, làm phim lại
rend|rent|rended|xé toạc, chia cắt
repay|repaid|repaid|hoàn trả, trả lại
reread|reread|reread|đọc lại
rerun|reran|rerun|chiếu lại, chạy lại
resell|resold|resold|bán lại
resend|resent|resent|gửi lại
reset|reset|reset|đặt lại
resew|resewed|resewn/resewed|may lại
resit|resat|resat|thi lại, ngồi lại
resleep|reslept|reslept|ngủ lại
"""

def _doc_dong_tu():
    ds = []
    for dong in _DONG_TU_TXT.strip().splitlines():
        dong = dong.strip()
        if not dong or dong.startswith("#"):
            continue
        v1, v2, v3, nghia = [x.strip() for x in dong.split("|")]
        ds.append({"v1": v1, "v2": v2, "v3": v3, "nghia": nghia})
    return ds


DONG_TU = _doc_dong_tu()


# ==============================================================
# 2. HỌC KÌ: gán học kì cho từng câu + sửa câu Toán bị xếp nhầm vào Ngữ văn
# ==============================================================
_RE_NHAN_HK = re.compile(r"^\s*Kì\s*([12])\s*[-–—:]\s*")
_RE_TOAN_LAC = re.compile(
    r"Δ|Viète|phương trình|parabol|y = ax²|hình trụ|hình nón|hình cầu|mặt cầu|"
    r"tứ giác nội tiếp|góc nội tiếp|Góc nội tiếp|Góc ở tâm|cung tròn|hình quạt|"
    r"đường kính vuông góc|tiếp tuyến", re.I)
_RE_HK1_LAC = re.compile(r"đường kính vuông góc|tiếp tuyến", re.I)


def _tach_nhan(hoi):
    """'Kì 1 - Nội dung' -> (1, 'Nội dung');  không có nhãn -> (0, 'Nội dung')."""
    m = _RE_NHAN_HK.match(hoi)
    if m:
        return int(m.group(1)), hoi[m.end():].strip()
    return 0, hoi.strip()


def _doan_hk_toan(hoi):
    """Câu Toán không ghi nhãn: đoán theo nội dung (căn, hệ pt, tam giác, đường thẳng = HK1)."""
    hk1 = "√" in hoi or "Hệ phương trình" in hoi or hoi.startswith(("Tam giác", "Đường thẳng", "Hàm số y = (m"))
    return 1 if hk1 else 2


def chuan_hoa_ngan_hang(ngan_hang):
    """Trả về (số câu chuyển từ Văn sang Toán, số câu trùng bị bỏ)."""
    chuyen = trung = 0
    if "van" in ngan_hang and "toan" in ngan_hang:
        van, toan = ngan_hang["van"]["cau"], ngan_hang["toan"]["cau"]
        da_co = {_tach_nhan(c["hoi"])[1].lower() for c in toan}
        giu = []
        for c in van:
            if _RE_TOAN_LAC.search(c["hoi"]):
                _, noi_dung = _tach_nhan(c["hoi"])
                if noi_dung.lower() in da_co:
                    trung += 1
                    continue
                c["hoi"] = ("Kì 1 - " if _RE_HK1_LAC.search(noi_dung) else "Kì 2 - ") + noi_dung
                toan.append(c)
                chuyen += 1
            else:
                giu.append(c)
        van[:] = giu
    for ma, mon in ngan_hang.items():
        for c in mon["cau"]:
            if "hk" in c:
                continue
            hk, noi_dung = _tach_nhan(c["hoi"])
            if not hk:
                hk = _doan_hk_toan(noi_dung) if ma == "toan" else 1
            c["hk"], c["hoi"] = hk, noi_dung
    return chuyen, trung


# ==============================================================
# 3. ĐỀ THI (đề ôn luyện tự ghép + đề thật nạp từ thư mục de_thi)
# ==============================================================
CAU_TRUC_DE = {
    "gk1": {"ten": "Giữa kì 1", "hk": 1, "so_cau": 20, "thoi_gian": 25},
    "ck1": {"ten": "Cuối kì 1", "hk": 1, "so_cau": 30, "thoi_gian": 40},
    "gk2": {"ten": "Giữa kì 2", "hk": 2, "so_cau": 20, "thoi_gian": 25},
    "ck2": {"ten": "Cuối kì 2", "hk": 2, "so_cau": 30, "thoi_gian": 40},
    "ts10": {"ten": "Tuyển sinh 10", "hk": 0, "so_cau": 40, "thoi_gian": 60},
}
# Đề giữa kì môn Toán chỉ lấy nửa đầu học kì (nhận diện bằng từ khóa)
_GIUA_KI_TOAN = {
    1: re.compile(r"√|căn|[Hh]ệ phương trình|hàm số|đường thẳng|hệ số góc|Góc tạo bởi|bậc nhất"),
    2: re.compile(r"x²|Vi-ét|Viète|nghiệm|parabol|Δ|phương trình"),
}
DE_THI = {}

MAU_DE_THI = """# ============ FILE MẪU — file nào bắt đầu bằng dấu _ sẽ bị bỏ qua ============
# Cách thêm đề thật:
#   1. Copy file này, đổi tên (KHÔNG bắt đầu bằng dấu _), ví dụ: ts10_toan_2025.txt
#   2. Sửa phần đầu (trước dòng ---) và chép các câu hỏi vào, mỗi câu theo mẫu bên dưới
#   3. Chạy lại web -> đề xuất hiện ở mục "Đề thi"
# Môn: toan | van | anh        Loại: gk1 | ck1 | gk2 | ck2 | ts10
# Mỗi câu có 4 đáp án A, B, C, D; dòng "Đáp án:" ghi chữ cái đúng; dòng "Giải:" có thể bỏ trống.
Tên: Đề tuyển sinh 10 môn Toán (đề mẫu để thử)
Môn: toan
Loại: ts10
Năm: 2025
Nguồn: Ghi nguồn đề ở đây (vd: Sở GD&ĐT ...)
Thời gian: 60
---
Câu 1. Giá trị của biểu thức √16 + √9 là:
A. 5
B. 7
C. 25
D. 12
Đáp án: B
Giải: √16 = 4, √9 = 3 nên 4 + 3 = 7.

Câu 2. Phương trình x² − 5x + 6 = 0 có tập nghiệm là:
A. {1; 6}
B. {−2; −3}
C. {2; 3}
D. {−1; 6}
Đáp án: C
Giải: Δ = 1 nên x = (5 ± 1) / 2, tức là x = 3 hoặc x = 2.
"""

_KHOA_DAU_DE = {"tên": "ten", "ten": "ten", "môn": "mon", "mon": "mon", "loại": "loai", "loai": "loai",
                "năm": "nam", "nam": "nam", "nguồn": "nguon", "nguon": "nguon",
                "thời gian": "thoi_gian", "thoi gian": "thoi_gian"}


def _doc_de_ngoai(duong_dan):
    """Đọc 1 file đề (.txt). Trả về (đề hoặc None, số câu bị bỏ vì thiếu đáp án)."""
    with open(duong_dan, encoding="utf-8-sig") as f:
        van_ban = f.read().replace("\r\n", "\n")
    phan = re.split(r"^---\s*$", van_ban, maxsplit=1, flags=re.M)
    if len(phan) < 2:
        return None, 0
    dau = {}
    for dong in phan[0].split("\n"):
        if dong.strip().startswith("#") or ":" not in dong:
            continue
        k, _, v = dong.partition(":")
        k = _KHOA_DAU_DE.get(k.strip().lower())
        if k:
            dau[k] = v.strip()
    cau, cur, truong = [], None, None
    for dong in phan[1].split("\n"):
        s = dong.strip()
        if not s:
            continue
        m = re.match(r"^Câu\s*\d+\s*[.:)]\s*(.*)$", s, re.I)
        if m:
            cur = {"hoi": m.group(1), "lua_chon": [], "dap_an": -1, "giai": "", "hk": 0}
            cau.append(cur)
            truong = "hoi"
            continue
        if cur is None:
            continue
        m = re.match(r"^([A-D])\s*[.)]\s*(.*)$", s)
        if m and len(cur["lua_chon"]) == "ABCD".index(m.group(1)):
            cur["lua_chon"].append(m.group(2))
            truong = "opt"
            continue
        m = re.match(r"^Đáp án\s*[:：]\s*([A-D])", s, re.I)
        if m:
            cur["dap_an"] = "ABCD".index(m.group(1).upper())
            truong = None
            continue
        m = re.match(r"^Giải(?: thích)?\s*[:：]\s*(.*)$", s, re.I)
        if m:
            cur["giai"] = m.group(1)
            truong = "giai"
            continue
        if truong == "hoi":
            cur["hoi"] += " " + s
        elif truong == "opt":
            cur["lua_chon"][-1] += " " + s
        elif truong == "giai":
            cur["giai"] += " " + s
    tot = []
    for c in cau:
        if len(c["lua_chon"]) >= 2 and 0 <= c["dap_an"] < len(c["lua_chon"]):
            c["hoi"] = html.escape(c["hoi"], quote=False)
            c["lua_chon"] = [html.escape(x, quote=False) for x in c["lua_chon"]]
            c["giai"] = html.escape(c["giai"], quote=False)
            tot.append(c)
    return ({"dau": dau, "cau": tot} if tot else None), len(cau) - len(tot)


def _chon_cau_on_luyen(ngan_hang, ma, loai):
    """Trả về danh sách SO_DE_MOI_LOAI đề (mỗi đề là list câu), cố định cho mỗi lần chạy."""
    ct = CAU_TRUC_DE[loai]
    n = ct["so_cau"]
    giua_ki = loai.startswith("gk")

    def pool(hk, can):
        ds = [c for c in ngan_hang[ma]["cau"] if c["hk"] == hk]
        if giua_ki and ma == "toan" and hk in _GIUA_KI_TOAN:
            loc = [c for c in ds if _GIUA_KI_TOAN[hk].search(c["hoi"])]
            if len(loc) >= can:
                ds = loc
        return ds

    if ct["hk"]:
        nguon = [(pool(ct["hk"], n), n)]
    else:
        nguon = [(pool(1, n // 2), n // 2), (pool(2, n - n // 2), n - n // 2)]
    co_so = []
    for i, (ds, can) in enumerate(nguon):
        ds = list(ds)
        random.Random("%s|%s|%d" % (ma, loai, i)).shuffle(ds)
        co_so.append((ds, min(can, len(ds))))
    ket_qua = []
    for k in range(SO_DE_MOI_LOAI):
        de = []
        for ds, can in co_so:
            de += [ds[(k * can + i) % len(ds)] for i in range(can)] if ds else []
        if len(de) < 5:
            continue
        random.Random("%s|%s|de%d" % (ma, loai, k)).shuffle(de)
        ket_qua.append(de)
    return ket_qua


def xay_dung_de_thi(ngan_hang):
    """Dựng DE_THI. Trả về (số đề ôn luyện, số đề thật, danh sách cảnh báo)."""
    DE_THI.clear()
    canh_bao = []
    for loai, ct in CAU_TRUC_DE.items():
        for ma, mon in ngan_hang.items():
            for k, cau in enumerate(_chon_cau_on_luyen(ngan_hang, ma, loai)):
                de_id = "%s-%s-%d" % (loai, ma, k + 1)
                DE_THI[de_id] = {
                    "id": de_id, "ten": "%s 9 · %s · Đề số %d" % (mon["ten"], ct["ten"], k + 1),
                    "mon": ma, "mon_ten": mon["ten"], "icon": mon["icon"], "loai": loai, "loai_ten": ct["ten"],
                    "nam": "", "nguon": "Ghép từ ngân hàng câu hỏi", "that": False,
                    "thoi_gian": ct["thoi_gian"], "cau": cau}
    so_on = len(DE_THI)
    so_ngoai = 0
    try:
        moi_tao = not os.path.isdir(THU_MUC_DE_THI)
        os.makedirs(THU_MUC_DE_THI, exist_ok=True)
        if moi_tao:
            with open(os.path.join(THU_MUC_DE_THI, "_mau_de_thi.txt"), "w", encoding="utf-8") as f:
                f.write(MAU_DE_THI)
        for ten_file in sorted(os.listdir(THU_MUC_DE_THI)):
            if ten_file.startswith("_") or not ten_file.lower().endswith(".txt"):
                continue
            try:
                de, bo = _doc_de_ngoai(os.path.join(THU_MUC_DE_THI, ten_file))
            except Exception as e:
                canh_bao.append("%s: không đọc được (%s)" % (ten_file, e))
                continue
            if not de:
                canh_bao.append("%s: không có câu hỏi hợp lệ (kiểm tra dòng --- và đáp án)" % ten_file)
                continue
            if bo:
                canh_bao.append("%s: bỏ %d câu thiếu đáp án/đáp án sai định dạng" % (ten_file, bo))
            d = de["dau"]
            ma = d.get("mon", "").lower()
            loai = d.get("loai", "ts10").lower()
            if ma not in ngan_hang or loai not in CAU_TRUC_DE:
                canh_bao.append("%s: 'Môn' phải là toan/van/anh và 'Loại' là gk1/ck1/gk2/ck2/ts10" % ten_file)
                continue
            try:
                tg = int(re.sub(r"\D", "", d.get("thoi_gian", "")) or 45)
            except ValueError:
                tg = 45
            de_id = "ngoai-" + re.sub(r"[^0-9A-Za-z_-]+", "_", os.path.splitext(ten_file)[0])
            DE_THI[de_id] = {
                "id": de_id, "ten": html.escape(d.get("ten") or os.path.splitext(ten_file)[0], quote=False),
                "mon": ma, "mon_ten": ngan_hang[ma]["ten"], "icon": ngan_hang[ma]["icon"],
                "loai": loai, "loai_ten": CAU_TRUC_DE[loai]["ten"],
                "nam": html.escape(d.get("nam", ""), quote=False),
                "nguon": html.escape(d.get("nguon") or "Đề sưu tầm", quote=False), "that": True,
                "thoi_gian": tg, "cau": de["cau"]}
            so_ngoai += 1
    except OSError as e:
        canh_bao.append("Không tạo/đọc được thư mục de_thi: %s" % e)
    return so_on, so_ngoai, canh_bao


# ==============================================================
# 4. TÀI KHOẢN: đăng ký / đăng nhập / Google / đồng bộ tiến trình
# ==============================================================
_khoa_db = threading.Lock()
_DB = None
_RE_TEN_DN = re.compile(r"^[a-z0-9_.]{3,20}$")
_THU_SAI = {}
_DEM_AI = {}
_TLS = threading.local()


def _nap_db():
    global _DB
    if _DB is None:
        try:
            with open(FILE_TAI_KHOAN, encoding="utf-8") as f:
                _DB = json.load(f)
        except (OSError, ValueError):
            _DB = {}
        _DB.setdefault("users", {})
        _DB.setdefault("sessions", {})
    return _DB


def _luu_db():
    tam = FILE_TAI_KHOAN + ".tmp"
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(_DB, f, ensure_ascii=False)
    os.replace(tam, FILE_TAI_KHOAN)


def _bam_mk(mk):
    muoi = secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", mk.encode("utf-8"), bytes.fromhex(muoi), 200000)
    return {"muoi": muoi, "bam": h.hex()}


def _dung_mk(mk, rec):
    if not rec:
        return False
    h = hashlib.pbkdf2_hmac("sha256", mk.encode("utf-8"), bytes.fromhex(rec["muoi"]), 200000)
    return hmac.compare_digest(h.hex(), rec["bam"])


def cong_khai(u):
    g = u.get("google") or {}
    return {"id": u["id"], "ten": u["ten"], "ten_dn": u.get("ten_dn", ""), "email": g.get("email", ""),
            "anh": g.get("anh", ""), "co_google": bool(g), "co_mat_khau": bool(u.get("mk"))}


def tao_phien(uid):
    token = secrets.token_urlsafe(32)
    with _khoa_db:
        db = _nap_db()
        bay_gio = time.time()
        for k in [k for k, v in db["sessions"].items() if v["het_han"] < bay_gio]:
            del db["sessions"][k]
        db["sessions"][hashlib.sha256(token.encode()).hexdigest()] = {"uid": uid, "het_han": bay_gio + THOI_HAN_PHIEN}
        _luu_db()
    return token


def huy_phien(token):
    if not token:
        return
    with _khoa_db:
        _nap_db()["sessions"].pop(hashlib.sha256(token.encode()).hexdigest(), None)
        _luu_db()


def nguoi_tu_token(token):
    if not token:
        return None
    with _khoa_db:
        db = _nap_db()
        s = db["sessions"].get(hashlib.sha256(token.encode()).hexdigest())
        if not s or s["het_han"] < time.time():
            return None
        return db["users"].get(s["uid"])


def dang_ky(ten_dn, ten, mk):
    ten_dn = (ten_dn or "").strip().lower()
    ten = re.sub(r"\s+", " ", (ten or "").strip())[:30] or ten_dn
    mk = mk or ""
    if not _RE_TEN_DN.match(ten_dn):
        return None, "Tên đăng nhập gồm 3–20 ký tự: chữ thường không dấu, số, dấu _ hoặc dấu chấm."
    if len(mk) < 6:
        return None, "Mật khẩu cần có ít nhất 6 ký tự."
    if len(mk) > 100:
        return None, "Mật khẩu quá dài (tối đa 100 ký tự)."
    with _khoa_db:
        db = _nap_db()
        if any(u.get("ten_dn") == ten_dn for u in db["users"].values()):
            return None, "Tên đăng nhập này đã có người dùng, hãy chọn tên khác."
        uid = secrets.token_hex(6)
        u = {"id": uid, "ten_dn": ten_dn, "ten": ten, "mk": _bam_mk(mk), "google": None,
             "tao_luc": int(time.time()), "du_lieu": {}}
        db["users"][uid] = u
        _luu_db()
    return u, None


def dang_nhap(ten_dn, mk, ip):
    ten_dn = (ten_dn or "").strip().lower()
    khoa = (ip, ten_dn)
    gan_day = [t for t in _THU_SAI.get(khoa, []) if t > time.time() - 600]
    _THU_SAI[khoa] = gan_day
    if len(gan_day) >= 8:
        return None, "Bạn nhập sai nhiều lần liên tiếp. Hãy thử lại sau khoảng 10 phút."
    u = None
    if ten_dn:
        with _khoa_db:
            u = next((x for x in _nap_db()["users"].values() if x.get("ten_dn") == ten_dn), None)
    if u and _dung_mk(mk or "", u.get("mk")):
        _THU_SAI.pop(khoa, None)
        return u, None
    _THU_SAI.setdefault(khoa, []).append(time.time())
    return None, "Sai tên đăng nhập hoặc mật khẩu."


def xac_minh_google(credential):
    cid = google_client_id()
    if not cid:
        raise ValueError("Web chưa cấu hình GOOGLE_CLIENT_ID nên chưa dùng được đăng nhập Google.")
    if not credential or not isinstance(credential, str):
        raise ValueError("Không nhận được thông tin đăng nhập từ Google.")
    url = "https://oauth2.googleapis.com/tokeninfo?id_token=" + quote(credential, safe="")
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            info = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError:
        raise ValueError("Phiên đăng nhập Google không hợp lệ hoặc đã hết hạn, hãy thử lại.")
    except Exception:
        raise ValueError("Máy chủ không kết nối được tới Google (kiểm tra Internet).")
    if info.get("aud") != cid:
        raise ValueError("Client ID không khớp. Kiểm tra lại GOOGLE_CLIENT_ID trong mo_rong.py.")
    if info.get("iss") not in ("accounts.google.com", "https://accounts.google.com"):
        raise ValueError("Token Google không hợp lệ.")
    try:
        if int(info.get("exp", 0)) < time.time():
            raise ValueError("Phiên đăng nhập Google đã hết hạn, hãy thử lại.")
    except (TypeError, ValueError) as e:
        raise ValueError(str(e) or "Token Google không hợp lệ.")
    if str(info.get("email_verified", "")).lower() != "true":
        raise ValueError("Email Google này chưa được xác minh.")
    anh = info.get("picture", "")
    return {"sub": str(info.get("sub", "")), "email": info.get("email", ""),
            "ten": (info.get("name") or info.get("email") or "Bạn")[:30],
            "anh": anh if isinstance(anh, str) and anh.startswith("https://") else ""}


def dang_nhap_google(info):
    with _khoa_db:
        db = _nap_db()
        for u in db["users"].values():
            if (u.get("google") or {}).get("sub") == info["sub"]:
                u["google"].update(email=info["email"], anh=info["anh"])
                _luu_db()
                return u
        uid = secrets.token_hex(6)
        u = {"id": uid, "ten_dn": "", "ten": info["ten"], "mk": None,
             "google": {"sub": info["sub"], "email": info["email"], "anh": info["anh"]},
             "tao_luc": int(time.time()), "du_lieu": {}}
        db["users"][uid] = u
        _luu_db()
        return u


def lien_ket_google(uid, info):
    with _khoa_db:
        db = _nap_db()
        for u in db["users"].values():
            if u["id"] != uid and (u.get("google") or {}).get("sub") == info["sub"]:
                return None, "Tài khoản Google này đã được liên kết với một tài khoản khác."
        u = db["users"].get(uid)
        if not u:
            return None, "Không tìm thấy tài khoản."
        u["google"] = {"sub": info["sub"], "email": info["email"], "anh": info["anh"]}
        _luu_db()
        return u, None


def huy_lien_ket_google(uid):
    with _khoa_db:
        u = _nap_db()["users"].get(uid)
        if not u:
            return None, "Không tìm thấy tài khoản."
        if not u.get("google"):
            return None, "Tài khoản này chưa liên kết với Google."
        if not u.get("mk"):
            return None, "Tài khoản này chỉ đăng nhập bằng Google nên chưa thể hủy liên kết."
        u["google"] = None
        _luu_db()
        return u, None


def luu_du_lieu(uid, du_lieu):
    if not isinstance(du_lieu, dict):
        return False
    sach = {k: v for k, v in du_lieu.items() if k in KHOA_DONG_BO}
    if len(json.dumps(sach, ensure_ascii=False)) > 800000:
        return False
    with _khoa_db:
        u = _nap_db()["users"].get(uid)
        if not u:
            return False
        u["du_lieu"] = sach
        u["luu_luc"] = int(time.time())
        _luu_db()
    return True


def _het_luot_ai(khoa):
    bay_gio = time.time()
    t = [x for x in _DEM_AI.get(khoa, []) if x > bay_gio - 3600]
    if len(t) >= GIOI_HAN_AI_MOI_GIO:
        _DEM_AI[khoa] = t
        return True
    t.append(bay_gio)
    _DEM_AI[khoa] = t
    return False


# ==============================================================
# 5. GẮN VÀO MÁY CHỦ CŨ
# ==============================================================
def _tra(self, obj, ma=200, cookie=None):
    data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    self.send_response(ma)
    self.send_header("Content-Type", "application/json; charset=utf-8")
    self.send_header("Cache-Control", "no-store")
    self.send_header("Content-Length", str(len(data)))
    if cookie:
        self.send_header("Set-Cookie", cookie)
    self.end_headers()
    self.wfile.write(data)


def _lay_token(self):
    for phan in self.headers.get("Cookie", "").split(";"):
        k, _, v = phan.strip().partition("=")
        if k == "phien":
            return v
    return ""


def _cookie(self, token, xoa=False):
    s = "phien=%s; Path=/; HttpOnly; SameSite=Lax; Max-Age=%s" % ("" if xoa else token, 0 if xoa else THOI_HAN_PHIEN)
    if self.headers.get("X-Forwarded-Proto", "").lower() == "https" or "https" in self.headers.get("Cf-Visitor", ""):
        s += "; Secure"
    return s


def _xu_ly_get(self, g):
    p = urlparse(self.path).path
    nguoi = nguoi_tu_token(_lay_token(self))
    if p == "/api/cau-hinh":
        _tra(self, {"google_client_id": google_client_id()})
    elif p == "/api/me":
        _tra(self, {"dang_nhap": bool(nguoi), "nguoi_dung": cong_khai(nguoi) if nguoi else None})
    elif p == "/api/du-lieu":
        if not nguoi:
            _tra(self, {"loi": "Chưa đăng nhập"}, 401)
        else:
            _tra(self, {"du_lieu": nguoi.get("du_lieu", {}), "luu_luc": nguoi.get("luu_luc", 0)})
    elif p == "/api/chat/trangthai":
        duoc, ly_do = g["co_ai"]()
        _tra(self, {"che_do": "ai" if duoc else "offline", "ly_do": ly_do,
                    "can_dang_nhap": bool(duoc and YEU_CAU_DANG_NHAP_AI and not nguoi)})
    elif p == "/api/mon":
        ch, so_cau = g["CAU_HOI"], g["SO_CAU"]
        _tra(self, [{"ma": k, "ten": v["ten"], "icon": v["icon"], "so_cau": min(so_cau, len(v["cau"])),
                     "thoi_gian": v["thoi_gian"], "tong": len(v["cau"]),
                     "hk": {"1": [i for i, c in enumerate(v["cau"]) if c["hk"] == 1],
                            "2": [i for i, c in enumerate(v["cau"]) if c["hk"] == 2]}}
                    for k, v in ch.items()])
    elif p.startswith("/api/de/"):
        _de_luyen_tap(self, g, p.split("/")[-1])
    elif p == "/api/dethi":
        ks = ("id", "ten", "mon", "mon_ten", "icon", "loai", "loai_ten", "nam", "nguon", "that", "thoi_gian")
        _tra(self, [dict({k: d[k] for k in ks}, so_cau=len(d["cau"])) for d in DE_THI.values()])
    elif p.startswith("/api/dethi/"):
        de = DE_THI.get(unquote(p[len("/api/dethi/"):]))
        if not de:
            _tra(self, {"loi": "Không có đề này"}, 404)
        else:
            _tra(self, {"id": de["id"], "ten": de["ten"], "thoi_gian": de["thoi_gian"],
                        "cau": [{"hoi": c["hoi"], "lua_chon": c["lua_chon"], "hk": c.get("hk", 0)} for c in de["cau"]]})
    elif p == "/api/dongtu":
        _tra(self, DONG_TU)
    else:
        return False
    return True


def _de_luyen_tap(self, g, ma):
    ch = g["CAU_HOI"]
    if ma not in ch:
        return _tra(self, {"loi": "Không có môn này"}, 404)
    mon = ch[ma]
    qs = parse_qs(urlparse(self.path).query)
    try:
        hk = int(qs.get("hk", ["0"])[0])
    except ValueError:
        hk = 0
    if hk not in (0, 1, 2):
        hk = 0
    pool = [i for i, c in enumerate(mon["cau"]) if hk == 0 or c["hk"] == hk]
    khung = {"ten": mon["ten"], "icon": mon["icon"], "thoi_gian": mon["thoi_gian"]}
    if not pool:
        return _tra(self, dict(khung, cau=[], het_vong=True, con_lai=0))
    so_lay = min(g["SO_CAU"], len(pool))
    da_ra = {int(x) for x in qs.get("da", [""])[0].split(",") if x.isdigit()} & set(pool)
    chua = [i for i in pool if i not in da_ra]
    random.shuffle(chua)
    het_vong = len(chua) < so_lay
    if het_vong:
        cu = [i for i in pool if i not in set(chua)]
        random.shuffle(cu)
        chon = chua + cu[:so_lay - len(chua)]
        con_lai = max(0, len(pool) - so_lay)
    else:
        chon = chua[:so_lay]
        con_lai = len(chua) - so_lay
    random.shuffle(chon)
    cau = [{"id": i, "hoi": mon["cau"][i]["hoi"], "lua_chon": mon["cau"][i]["lua_chon"], "hk": mon["cau"][i]["hk"]}
           for i in chon]
    _tra(self, dict(khung, cau=cau, het_vong=het_vong, con_lai=con_lai))


_ROUTE_POST = {"/api/dang-ky", "/api/dang-nhap", "/api/dang-nhap-google", "/api/lien-ket-google",
               "/api/huy-lien-ket-google", "/api/dang-xuat", "/api/du-lieu", "/api/dethi/cham"}


def _xu_ly_post(self, g):
    try:
        do_dai = int(self.headers.get("Content-Length", 0))
    except ValueError:
        do_dai = 0
    if do_dai > 3000000:
        _tra(self, {"loi": "Dữ liệu quá lớn"}, 413)
        return True
    tho = self.rfile.read(do_dai) if do_dai > 0 else b""
    p = self.path.split("?")[0]
    token = _lay_token(self)
    nguoi = nguoi_tu_token(token)
    _TLS.nguoi = nguoi
    if p not in _ROUTE_POST:
        self.rfile = io.BytesIO(tho)
        return False
    try:
        du_lieu = json.loads(tho.decode("utf-8"))
        if not isinstance(du_lieu, dict):
            raise ValueError
    except ValueError:
        _tra(self, {"loi": "Dữ liệu không hợp lệ"}, 400)
        return True

    def vao_phien(u):
        _tra(self, {"ok": True, "nguoi_dung": cong_khai(u)}, cookie=_cookie(self, tao_phien(u["id"])))

    if p in ("/api/dang-ky", "/api/dang-nhap"):
        if p == "/api/dang-ky":
            u, loi = dang_ky(du_lieu.get("ten_dn"), du_lieu.get("ten"), du_lieu.get("mat_khau"))
        else:
            u, loi = dang_nhap(du_lieu.get("ten_dn"), du_lieu.get("mat_khau"), self.client_address[0])
        if loi:
            _tra(self, {"loi": loi}, 400)
        else:
            vao_phien(u)
        return True
    if p in ("/api/dang-nhap-google", "/api/lien-ket-google"):
        try:
            info = xac_minh_google(du_lieu.get("credential"))
        except ValueError as e:
            _tra(self, {"loi": str(e)}, 400)
            return True
        if p == "/api/dang-nhap-google":
            vao_phien(dang_nhap_google(info))
            return True
        if not nguoi:
            _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
            return True
        u, loi = lien_ket_google(nguoi["id"], info)
        _tra(self, {"loi": loi} if loi else {"ok": True, "nguoi_dung": cong_khai(u)}, 400 if loi else 200)
        return True
    if p == "/api/dang-xuat":
        huy_phien(token)
        _tra(self, {"ok": True}, cookie=_cookie(self, "", xoa=True))
        return True
    if p == "/api/dethi/cham":
        de = DE_THI.get(str(du_lieu.get("id", "")))
        if not de:
            _tra(self, {"loi": "Không có đề này"}, 404)
            return True
        tl = du_lieu.get("tra_loi")
        tl = tl if isinstance(tl, list) else []
        dung, chi_tiet = 0, []
        for i, c in enumerate(de["cau"]):
            try:
                chon = int(tl[i]) if i < len(tl) else -1
            except (TypeError, ValueError):
                chon = -1
            if chon == c["dap_an"]:
                dung += 1
            chi_tiet.append(dict(c, chon=chon))
        tong = len(de["cau"]) or 1
        _tra(self, {"ten": de["ten"], "dung": dung, "tong": tong, "diem": round(dung / tong * 10, 1),
                    "chi_tiet": chi_tiet})
        return True
    if not nguoi:
        _tra(self, {"loi": "Bạn cần đăng nhập trước"}, 401)
        return True
    if p == "/api/du-lieu":
        ok = luu_du_lieu(nguoi["id"], du_lieu.get("du_lieu"))
        _tra(self, {"ok": True} if ok else {"loi": "Dữ liệu không hợp lệ hoặc quá lớn"}, 200 if ok else 400)
        return True
    if p == "/api/huy-lien-ket-google":
        u, loi = huy_lien_ket_google(nguoi["id"])
        _tra(self, {"loi": loi} if loi else {"ok": True, "nguoi_dung": cong_khai(u)}, 400 if loi else 200)
        return True
    return False


CSS_MO_RONG = r"""
/* ===== mo_rong: thanh điều hướng có nút tài khoản ===== */
.nav{overflow:visible}
.tabs{display:flex;gap:6px;overflow-x:auto;flex:1;min-width:0;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.tabs>.tab:first-child{margin-left:auto}
.tab.dnNut{flex:none;background:linear-gradient(135deg,var(--hong),var(--p2));color:#fff;box-shadow:0 4px 12px rgba(236,72,153,.3)}
.tab.dnNut:hover{color:#fff;filter:brightness(1.07)}
.tab.tkNut{flex:none;display:flex;align-items:center;gap:8px;padding:4px 14px 4px 4px;border:1px solid var(--vien);background:#fff;color:var(--chu)}
.tab.tkNut:hover{background:#f5f7ff;color:var(--chu)}
.av{width:30px;height:30px;border-radius:50%;display:inline-grid;place-items:center;color:#fff;font-weight:800;font-size:14px;
background:linear-gradient(135deg,var(--p),var(--hong));flex:none;overflow:hidden}
.av img{width:100%;height:100%;object-fit:cover}
.chaoHero{display:inline-block;margin-bottom:12px;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.2);font-weight:700;font-size:14.5px}
.bao.info{background:#eef2ff;color:#3730a3;border-color:#c7d2fe}
.bao code,.ghd code{background:rgba(99,102,241,.14);padding:1px 6px;border-radius:5px;font-weight:600}

/* ===== màn hình đăng nhập ===== */
#authLop{position:fixed;inset:0;z-index:120;display:grid;place-items:center;padding:16px;overflow:auto;
background:linear-gradient(135deg,#6366f1 0%,#8b5cf6 50%,#ec4899 100%);animation:hien .35s ease}
#authLop .bong{position:absolute}
.authKhung{position:relative;display:grid;grid-template-columns:1fr 1.05fr;width:100%;max-width:900px;min-height:540px;
background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(30,27,75,.4)}
.authTrai{padding:44px 34px;color:#fff;display:flex;flex-direction:column;justify-content:center;gap:20px;
background:linear-gradient(135deg,#4f46e5,#7c3aed 55%,#db2777)}
.authTrai h2{font-size:28px;line-height:1.25;margin:0}
.authTrai ul{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.authTrai li{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.16);padding:12px 14px;border-radius:14px;font-weight:600;font-size:14.5px;line-height:1.4}
.authTrai li span{font-size:22px}
.authPhai{padding:38px 34px 30px;display:flex;flex-direction:column;justify-content:center;gap:14px;position:relative}
.authDong{position:absolute;right:14px;top:14px;border:0;width:34px;height:34px;border-radius:10px;background:#f1f5f9;color:var(--mo);cursor:pointer;font-size:15px}
.authDong:hover{background:#e2e8f0}
.authTab{display:grid;grid-template-columns:1fr 1fr;gap:6px;background:#eef2ff;padding:5px;border-radius:14px;margin-right:30px}
.authTab button{border:0;background:none;padding:10px;border-radius:10px;font:700 14.5px 'Be Vietnam Pro',sans-serif;color:var(--mo);cursor:pointer;transition:.2s}
.authTab button.on{background:#fff;color:var(--p);box-shadow:0 3px 10px rgba(99,102,241,.2)}
.authForm{display:grid;gap:12px}
.truong{display:flex;align-items:center;gap:10px;border:2px solid var(--vien);border-radius:14px;padding:0 14px;background:#fff;transition:.2s}
.truong:focus-within{border-color:var(--p);box-shadow:0 0 0 4px rgba(99,102,241,.13)}
.truong .bd{font-size:18px;opacity:.8}
.truong input,.truong input[type=text],.truong input[type=password]{border:0;outline:0;flex:1;min-width:0;width:auto;padding:13px 0;font:inherit;font-size:15px;background:transparent;border-radius:0}
.truong button{border:0;background:none;cursor:pointer;font-size:17px;padding:4px;opacity:.7}
.authLoi{display:none;padding:10px 14px;border-radius:12px;background:#fee2e2;color:#b91c1c;font-size:14px;font-weight:600;line-height:1.5}
.authLoi.hienra{display:block}
.hoac{display:flex;align-items:center;gap:12px;color:var(--mo);font-size:13px}
.hoac::before,.hoac::after{content:"";flex:1;height:1px;background:var(--vien)}
.khach{border:0;background:none;color:var(--p);font:700 14px 'Be Vietnam Pro',sans-serif;cursor:pointer;padding:6px}
.khach:hover{text-decoration:underline}
.gNutGia{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:300px;margin:auto;padding:11px 18px;
border:2px solid var(--vien);border-radius:999px;background:#fff;font:700 14.5px 'Be Vietnam Pro',sans-serif;color:var(--chu);cursor:pointer;transition:.2s}
.gNutGia:hover{border-color:#a5b4fc;background:#f5f7ff}
.gNutGia svg{width:20px;height:20px}
.ghd{text-align:left;margin-top:10px;background:#fffbeb;border:1px solid #fde68a;border-radius:14px;padding:12px 16px;font-size:13.5px;line-height:1.65;color:#78350f}
.ghd ol{margin:6px 0 0;padding-left:20px}.ghd li{margin:5px 0}
.authTab button:focus-visible,.khach:focus-visible,.gNutGia:focus-visible,.authDong:focus-visible,.hkNut:focus-visible{outline:3px solid #a5b4fc;outline-offset:2px}
@media(max-width:760px){.authKhung{grid-template-columns:1fr;min-height:0}.authTrai{display:none}.authPhai{padding:34px 22px 24px}}

/* ===== cửa sổ tài khoản ===== */
#tkLop{position:fixed;inset:0;z-index:110;display:grid;place-items:center;padding:16px;background:rgba(30,27,75,.5);backdrop-filter:blur(4px);animation:hien .25s ease}
.tkHop{background:#fff;border-radius:24px;width:100%;max-width:440px;max-height:100%;overflow-y:auto;box-shadow:0 24px 70px rgba(30,27,75,.4)}
.tkDau{position:relative;padding:28px 24px 20px;color:#fff;text-align:center;background:linear-gradient(135deg,#6366f1,#8b5cf6,#ec4899)}
.tkDau .av{width:76px;height:76px;font-size:32px;margin:0 auto 10px;border:4px solid rgba(255,255,255,.5);background:rgba(255,255,255,.25)}
.tkDau h3{margin:0;font-size:21px}.tkDau small{opacity:.92}
.tkDau .authDong{background:rgba(255,255,255,.22);color:#fff}
.tkThan{padding:20px 22px 24px;display:grid;gap:12px}
.tkDong{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--vien);border-radius:14px}
.tkDong b{display:block;font-size:14.5px}.tkDong small{color:var(--mo);line-height:1.4}
.tkDong .bd{font-size:22px;width:26px;text-align:center;flex:none}
.tkDong .bd svg{width:22px;height:22px;display:block}
.tkDong .tt2{margin-left:auto}
.tkDong .nut{margin-top:0;white-space:nowrap}

/* ===== học kì ===== */
.hkTag{display:inline-block;padding:2px 9px;border-radius:999px;font-size:11.5px;font-weight:800;margin-right:6px;vertical-align:2px}
.hkTag.h1{background:#e0e7ff;color:#4338ca}.hkTag.h2{background:#fce7f3;color:#be185d}
.hkLuoi{display:grid;gap:8px;margin-top:14px}
.hkNut{position:relative;text-align:left;border:2px solid var(--vien);background:#fff;border-radius:14px;padding:10px 14px 15px;cursor:pointer;
font-family:inherit;color:var(--chu);transition:.2s;overflow:hidden}
.hkNut:hover{transform:translateY(-2px);border-color:var(--p);box-shadow:0 8px 20px rgba(99,102,241,.18)}
.hkNut.h2:hover{border-color:var(--hong);box-shadow:0 8px 20px rgba(236,72,153,.18)}
.hkNut:disabled{opacity:.5;cursor:not-allowed;transform:none;box-shadow:none}
.hkNut b{display:block;font-size:15px}.hkNut span{display:block;font-size:12.5px;color:var(--mo);line-height:1.45;margin-top:2px}
.hkNut i{position:absolute;left:0;bottom:0;height:5px;background:linear-gradient(90deg,var(--p),var(--hong));border-radius:0 5px 0 0;transition:width .4s}

/* ===== đề thi ===== */
.dtThe .chips{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0 6px}
.chip.that{background:#d1fae5;color:#047857}
.dtThe .best{font-size:13px;color:var(--mo);margin:8px 0 10px}
#dtLoai .nut small{opacity:.85;font-weight:600}

/* ===== động từ bất quy tắc ===== */
.vbBang{width:100%;border-collapse:collapse;min-width:680px}
.vbBang th{background:#eef2ff;color:#4338ca;text-align:left;padding:12px;font-size:13.5px;position:sticky;top:0;z-index:1}
.vbBang td{padding:10px 12px;border-bottom:1px solid var(--vien);font-size:15px}
.vbBang tbody tr:hover td{background:#f8faff}
.vbBang td.v1{font-weight:800}
.vbBang td.k{font-weight:700;color:var(--p)}
.vbBang td.cc{transition:filter .2s}
.vbBang.che td.cc:not(.lo){filter:blur(7px);cursor:pointer;user-select:none}
.vbBang tr.thuoc td{opacity:.55}
.vbBang input[type=checkbox]{width:18px;height:18px;accent-color:#6366f1;cursor:pointer}
.vbBang .loa2{border:0;background:#eef2ff;color:var(--p);width:30px;height:30px;border-radius:9px;cursor:pointer;margin-left:6px}
.vbBang .loa2:hover{background:#e0e7ff}
.dang{display:inline-block;padding:2px 9px;border-radius:8px;font-size:12px;font-weight:800;background:#eef2ff;color:#4338ca}
.vbQ{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:10px 0;border-bottom:1px dashed var(--vien)}
.vbQ input[type=text]{width:150px}
.vbLegend{display:grid;gap:8px;margin:0;padding:0;list-style:none;line-height:1.6}

@media(prefers-reduced-motion:reduce){#authLop,#tkLop,.hkNut,.hkNut i{animation:none;transition:none}}
"""

JS_MO_RONG = r"""
/* mo_rong: chạy SAU script chính của trang. Toàn bộ nằm trong một hàm để không đụng tên biến của trang cũ,
   chỉ những hàm cần thay thế / gọi từ HTML mới được đưa ra ngoài (cuối file). */
(function(){
'use strict';
const $=id=>document.getElementById(id);
const $q=s=>document.querySelector(s);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const lay=u=>fetch(u,{cache:'no-store'}).then(r=>r.json());
const post=(u,b)=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{}),cache:'no-store'}).then(r=>r.json());
const ham=(ten,f)=>{try{f()}catch(e){console.warn('[mo_rong] '+ten,e)}};
const tagHK=h=>h?`<span class="hkTag h${h}">HK${h}</span>`:'';

let NGUOI=null, CH={google_client_id:''}, hkHT=0, hkLT=0, MI={}, modeAuth='dn';
const KEYSYNC=['ls10','soNoi','da_toan','da_van','da_anh','chat10','dt_best','dongtu'];

/* ================= LƯU TRỮ THEO TÀI KHOẢN ================= */
const NS=()=>NGUOI?('u'+NGUOI.id+':'):'khach:';
function luu(k,v){
  try{localStorage.setItem(NS()+k,JSON.stringify(v))}catch(e){}
  if(NGUOI&&KEYSYNC.indexOf(k)>=0) henDongBo();
}
function doc(k,md){
  try{
    let r=localStorage.getItem(NS()+k);
    if(r===null&&!NGUOI) r=localStorage.getItem(k);
    if(r===null) return md;
    const v=JSON.parse(r); return v==null?md:v;
  }catch(e){return md}
}
let henTimer=null, lanDongBo='';
function goiDuLieu(){const o={};KEYSYNC.forEach(k=>{const v=doc(k,undefined);if(v!==undefined)o[k]=v});return o}
function henDongBo(){clearTimeout(henTimer);henTimer=setTimeout(dayDuLieu,1500)}
async function dayDuLieu(){
  clearTimeout(henTimer); henTimer=null;
  if(!NGUOI) return false;
  try{
    const r=await post('/api/du-lieu',{du_lieu:goiDuLieu()});
    if(r&&r.ok){lanDongBo=new Date().toLocaleTimeString('vi-VN');capNhatDongBoTxt();return true}
  }catch(e){}
  return false;
}
async function keoDuLieu(){
  let sv={};
  try{const r=await lay('/api/du-lieu');sv=(r&&r.du_lieu)||{}}catch(e){}
  if(Object.keys(sv).length){
    KEYSYNC.forEach(k=>{if(k in sv){try{localStorage.setItem(NS()+k,JSON.stringify(sv[k]))}catch(e){}}});
  }else{
    KEYSYNC.forEach(k=>{
      let raw=null;try{raw=localStorage.getItem('khach:'+k);if(raw===null)raw=localStorage.getItem(k)}catch(e){}
      if(raw!==null){try{localStorage.setItem(NS()+k,raw)}catch(e){}}
    });
    await dayDuLieu();
  }
}
window.addEventListener('pagehide',()=>{
  if(NGUOI&&henTimer){try{navigator.sendBeacon('/api/du-lieu',new Blob([JSON.stringify({du_lieu:goiDuLieu()})],{type:'application/json'}))}catch(e){}}
});

/* ================= ĐĂNG NHẬP / TÀI KHOẢN ================= */
const GICON='<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>';
const HD_GG=`<div class="ghd an"><b>Đăng nhập Google chưa được bật.</b> Làm một lần là xong (miễn phí):<ol>
<li>Vào <code>console.cloud.google.com</code> và tạo một Project mới.</li>
<li>Vào <b>APIs &amp; Services → OAuth consent screen</b> (hoặc <i>Google Auth Platform</i>): chọn <i>External</i>, điền tên ứng dụng, thêm email của bạn vào <i>Test users</i>.</li>
<li>Vào <b>Credentials → Create credentials → OAuth client ID</b>, chọn <i>Web application</i>. Ở <i>Authorized JavaScript origins</i> thêm <code>http://localhost:8000</code> và <code>http://localhost</code> (mở web bằng link cloudflared thì thêm cả link https đó).</li>
<li>Copy <b>Client ID</b> (dạng <code>…apps.googleusercontent.com</code>), dán vào biến <code>GOOGLE_CLIENT_ID</code> ở đầu file <code>mo_rong.py</code>, rồi chạy lại web.</li></ol></div>`;

const chuCai=s=>(String(s||'?').trim().charAt(0)||'?').toUpperCase();
const veAv=n=>(n&&n.anh)?`<span class="av"><img src="${esc(n.anh)}" referrerpolicy="no-referrer" alt=""></span>`:`<span class="av">${esc(chuCai(n&&n.ten))}</span>`;

function capNhatNutTK(){
  const b=$('tkNut'), h=$('chaoHero');
  if(b){
    if(NGUOI){b.className='tab tkNut';b.innerHTML=veAv(NGUOI)+`<span>${esc(String(NGUOI.ten).split(' ').slice(-1)[0])}</span>`}
    else{b.className='tab dnNut';b.textContent='🔐 Đăng nhập'}
  }
  if(h){
    if(NGUOI){h.textContent='👋 Chào '+NGUOI.ten+'! Hôm nay ôn gì nào?';h.classList.remove('an')}
    else h.classList.add('an');
  }
}
function nutTaiKhoan(){NGUOI?moTaiKhoan():moAuth()}

/* --- Google --- */
let gDaKhoiTao=false, modeG='dn';
function taiGoogle(cb){
  if(window.google&&window.google.accounts&&window.google.accounts.id) return cb(true);
  const s=document.createElement('script');s.src='https://accounts.google.com/gsi/client';s.async=true;s.defer=true;
  s.onload=()=>cb(true);s.onerror=()=>cb(false);document.head.appendChild(s);
}
async function gPhanHoi(r){
  const lk=modeG==='lk';
  let kq;try{kq=await post(lk?'/api/lien-ket-google':'/api/dang-nhap-google',{credential:r.credential})}catch(e){kq={loi:'Không kết nối được máy chủ.'}}
  if(kq.loi){lk?hienLoiTK(kq.loi):hienLoiAuth(kq.loi);return}
  try{localStorage.setItem('khach_ok','1')}catch(e){}
  if(lk){NGUOI=kq.nguoi_dung;capNhatNutTK();veTaiKhoan()}else location.reload();
}
function veNutGoogle(boxId,mode){
  const box=$(boxId);if(!box)return;box.innerHTML='';
  if(!CH.google_client_id){
    box.innerHTML=`<button type="button" class="gNutGia" onclick="this.nextElementSibling.classList.toggle('an')">${GICON}<span>${mode==='lk'?'Liên kết với Google':'Tiếp tục với Google'}</span></button>`+HD_GG;
    return;
  }
  taiGoogle(ok=>{
    if(!ok){box.innerHTML='<div class="authLoi hienra">Không tải được Google. Kiểm tra kết nối Internet rồi thử lại.</div>';return}
    if(!gDaKhoiTao){window.google.accounts.id.initialize({client_id:CH.google_client_id,callback:gPhanHoi});gDaKhoiTao=true}
    modeG=mode;
    window.google.accounts.id.renderButton(box,{theme:'outline',size:'large',shape:'pill',text:'continue_with',logo_alignment:'left',width:280});
  });
}

/* --- màn hình đăng nhập --- */
function dungAuth(){
  document.body.insertAdjacentHTML('beforeend',`<div id="authLop" class="an" role="dialog" aria-modal="true" aria-label="Đăng nhập">
  <span class="bong" style="width:260px;height:260px;left:-70px;top:-70px"></span>
  <span class="bong" style="width:150px;height:150px;right:6%;bottom:8%;animation-delay:2s"></span>
  <div class="authKhung">
    <div class="authTrai">
      <div style="font-size:44px">🎓</div>
      <h2>Ôn thi vào 10, tiến trình của bạn luôn được giữ lại</h2>
      <ul>
        <li><span>☁️</span>Điểm và lịch sử làm bài lưu theo tài khoản</li>
        <li><span>📱</span>Đăng nhập trên máy khác vẫn thấy tiến trình</li>
        <li><span>🤖</span>Đăng nhập để hỏi trợ lý AI</li>
      </ul>
    </div>
    <div class="authPhai">
      <button class="authDong" type="button" onclick="dungKhach()" aria-label="Đóng">✕</button>
      <div class="authTab"><button type="button" data-m="dn" onclick="datCheDoAuth('dn')">Đăng nhập</button><button type="button" data-m="dk" onclick="datCheDoAuth('dk')">Tạo tài khoản</button></div>
      <form id="authForm" class="authForm">
        <label class="truong an" id="truongTen"><span class="bd">🙂</span><input id="tenIn" type="text" placeholder="Tên hiển thị (vd: Minh Anh)" maxlength="30" autocomplete="nickname"></label>
        <label class="truong"><span class="bd">👤</span><input id="tdnIn" type="text" placeholder="Tên đăng nhập" maxlength="20" autocomplete="username" autocapitalize="off" spellcheck="false"></label>
        <label class="truong"><span class="bd">🔒</span><input id="mkIn" type="password" placeholder="Mật khẩu (từ 6 ký tự)" autocomplete="current-password"><button type="button" onclick="doiMK()" aria-label="Hiện hoặc ẩn mật khẩu">👁</button></label>
        <div class="authLoi" id="authLoi" role="alert"></div>
        <button class="nut" type="submit" id="authGui">Đăng nhập</button>
      </form>
      <div class="hoac">hoặc</div>
      <div id="gKhung" style="text-align:center"></div>
      <button type="button" class="khach" onclick="dungKhach()">Dùng thử không cần tài khoản</button>
    </div>
  </div></div>`);
  $('authForm').onsubmit=async e=>{
    e.preventDefault();
    const nut=$('authGui');nut.disabled=true;nut.textContent='Đang xử lý…';
    let r;
    try{r=await post(modeAuth==='dk'?'/api/dang-ky':'/api/dang-nhap',{ten:$('tenIn').value,ten_dn:$('tdnIn').value,mat_khau:$('mkIn').value})}
    catch(err){r={loi:'Không kết nối được máy chủ. Hãy kiểm tra cửa sổ Python còn đang chạy không.'}}
    nut.disabled=false;nut.textContent=modeAuth==='dk'?'Tạo tài khoản':'Đăng nhập';
    if(r.loi)return hienLoiAuth(r.loi);
    try{localStorage.setItem('khach_ok','1')}catch(err){}
    location.reload();
  };
}
function moAuth(){$('authLop').classList.remove('an');datCheDoAuth('dn')}
function dongAuth(){$('authLop').classList.add('an')}
function dungKhach(){try{localStorage.setItem('khach_ok','1')}catch(e){}dongAuth()}
function datCheDoAuth(m){
  modeAuth=m;
  document.querySelectorAll('#authLop .authTab button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));
  $('truongTen').classList.toggle('an',m!=='dk');
  $('authGui').textContent=m==='dk'?'Tạo tài khoản':'Đăng nhập';
  $('mkIn').autocomplete=m==='dk'?'new-password':'current-password';
  $('authLoi').classList.remove('hienra');
  veNutGoogle('gKhung','dn');
}
function hienLoiAuth(t){const e=$('authLoi');e.textContent='⚠️ '+t;e.classList.add('hienra')}
function doiMK(){const i=$('mkIn');i.type=i.type==='password'?'text':'password'}

/* --- cửa sổ tài khoản --- */
function dungTaiKhoan(){
  document.body.insertAdjacentHTML('beforeend',`<div id="tkLop" class="an" onclick="if(event.target===this)dongTaiKhoan()">
  <div class="tkHop" role="dialog" aria-modal="true" aria-label="Tài khoản">
    <div class="tkDau"><button class="authDong" type="button" onclick="dongTaiKhoan()" aria-label="Đóng">✕</button><div id="tkDauAv"></div><h3 id="tkTen"></h3><small id="tkPhu"></small></div>
    <div class="tkThan">
      <div class="authLoi" id="tkLoi" role="alert"></div>
      <div class="tkDong"><span class="bd">🔑</span><div><b>Mật khẩu</b><small id="tkMk"></small></div></div>
      <div class="tkDong"><span class="bd">${GICON}</span><div><b>Tài khoản Google</b><small id="tkGg"></small></div><span class="tt2" id="tkGgNut"></span></div>
      <div id="gKhung2" style="text-align:center"></div>
      <div class="tkDong"><span class="bd">☁️</span><div><b>Đồng bộ tiến trình</b><small id="tkDb"></small></div><button class="nut phu2 nho tt2" type="button" onclick="dongBoNgay()">Đồng bộ ngay</button></div>
      <button class="nut hong" type="button" onclick="dangXuat()">Đăng xuất</button>
    </div></div></div>`);
}
function moTaiKhoan(){veTaiKhoan();$('tkLop').classList.remove('an')}
function dongTaiKhoan(){$('tkLop').classList.add('an')}
function hienLoiTK(t){const e=$('tkLoi');e.textContent='⚠️ '+t;e.classList.add('hienra')}
function capNhatDongBoTxt(){const e=$('tkDb');if(e)e.textContent=lanDongBo?('Đã đồng bộ lúc '+lanDongBo):'Tự động lưu mỗi khi bạn làm bài'}
function veTaiKhoan(){
  const n=NGUOI;if(!n||!$('tkTen'))return;
  $('tkDauAv').innerHTML=veAv(n);$('tkTen').textContent=n.ten;$('tkPhu').textContent=n.ten_dn?('@'+n.ten_dn):(n.email||'');
  $('tkMk').textContent=n.co_mat_khau?'Đã đặt':'Chưa đặt (bạn đăng nhập bằng Google)';
  $('tkLoi').classList.remove('hienra');
  if(n.co_google){
    $('tkGg').textContent='Đã liên kết'+(n.email?' · '+n.email:'');$('gKhung2').innerHTML='';
    $('tkGgNut').innerHTML=n.co_mat_khau?'<button class="nut phu2 nho" type="button" onclick="huyLienKet()">Hủy liên kết</button>':'';
  }else{
    $('tkGg').textContent='Chưa liên kết';$('tkGgNut').innerHTML='';veNutGoogle('gKhung2','lk');
  }
  capNhatDongBoTxt();
}
async function huyLienKet(){
  if(!confirm('Hủy liên kết tài khoản Google? Bạn vẫn đăng nhập được bằng tên đăng nhập và mật khẩu.'))return;
  const r=await post('/api/huy-lien-ket-google',{});
  if(r.loi)return hienLoiTK(r.loi);
  NGUOI=r.nguoi_dung;capNhatNutTK();veTaiKhoan();
}
async function dongBoNgay(){const ok=await dayDuLieu();if(!ok)hienLoiTK('Chưa đồng bộ được, hãy thử lại sau.')}
async function dangXuat(){await dayDuLieu();try{await post('/api/dang-xuat',{})}catch(e){}location.reload()}

async function khoiDong(){
  try{CH=await lay('/api/cau-hinh')}catch(e){}
  try{const r=await lay('/api/me');if(r&&r.dang_nhap){NGUOI=r.nguoi_dung;await keoDuLieu()}}catch(e){}
  capNhatNutTK();
  let daChon=false;try{daChon=!!localStorage.getItem('khach_ok')}catch(e){}
  if(!NGUOI&&!daChon)moAuth();
}

/* ================= THAY CÁC HÀM CŨ: ĐIỀU HƯỚNG, LÝ THUYẾT, LUYỆN ĐỀ THEO HỌC KÌ ================= */
function moTab(t,mon){
  document.querySelectorAll('.tab[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
  document.querySelectorAll('.trang').forEach(s=>s.classList.toggle('on',s.id===t));
  if(t==='lythuyet'&&mon)chonMonLT(mon);
  if(t==='home')capNhatTK();
  if(t==='luyende')taiMon();
  if(t==='dethi')veDtDs();
  speechSynthesis.cancel();scrollTo({top:0,behavior:'smooth'});
}
function chonHkLT(h){
  hkLT=h;
  document.querySelectorAll('#ltHk .nut').forEach(b=>b.classList.toggle('phu2',+b.dataset.h!==h));
  veLT();
}
function veLT(){
  const q=$('ltTim').value.toLowerCase();
  const ds=dsLT=(LT[monLT]||[]).filter(x=>(!hkLT||x.ten.indexOf('[HK'+hkLT)===0)&&(!q||(x.ten+x.noi_dung).toLowerCase().includes(q)));
  $('ltDs').innerHTML=ds.length?ds.map((x,i)=>`<div class="the acc ${i===0&&!q?'mo':''}">
    <button onclick="this.parentElement.classList.toggle('mo')"><span class="so">${i+1}</span>${x.ten}<span class="mt">▼</span></button>
    <div class="nd">${x.noi_dung}<button class="nut phu2 nho" onclick="hoiLT(${i})">🤖 Hỏi AI thêm về chuyên đề này</button></div></div>`).join(''):'<p class="phu">Không tìm thấy chuyên đề phù hợp.</p>';
}

const MOTA={
  toan:{1:'Hệ phương trình, căn thức, hàm số, hệ thức lượng, đường tròn',2:'Phương trình bậc hai, Vi-ét, góc nội tiếp, hình khối'},
  van:{1:'Bài 1–5: truyền kì, thơ, truyện thơ Nôm, nghị luận, kịch',2:'Bài 6–10: chuyển thể, trinh thám, nhật dụng, danh thắng'},
  anh:{1:'Global Success Unit 1–6',2:'Global Success Unit 7–12'}};
const poolHK=(ma,hk)=>{const m=MI[ma];if(!m)return[];return hk?(m.hk[hk]||[]):(m.hk[1]||[]).concat(m.hk[2]||[])};
async function taiMon(){
  let ds;try{ds=await lay('/api/mon')}catch(e){return}
  ds.forEach(m=>{MI[m.ma]=m});
  const box=$('dsMon');if(!box)return;
  box.innerHTML=ds.map(m=>{
    const r=doc('da_'+m.ma,[]),S=new Set(Array.isArray(r)?r:[]);
    const nut=(hk,ten,mo)=>{
      const p=poolHK(m.ma,hk),lam=p.filter(i=>S.has(i)).length,pt=p.length?Math.round(lam/p.length*100):0;
      return `<button type="button" class="hkNut ${hk?'h'+hk:''}" ${p.length?'':'disabled'} onclick="batDau('${m.ma}',${hk})"><b>${ten}</b><span>${mo}</span><span>${p.length} câu · đã làm ${lam}</span><i style="width:${pt}%"></i></button>`;
    };
    return `<div class="the mon" style="cursor:default"><div class="ic" style="background:${MAU[m.ma]}">${m.icon}</div><h3>${m.ten}</h3>
      <p>Mỗi đề ${m.so_cau} câu · ${m.thoi_gian} phút</p>
      <div class="hkLuoi">${nut(1,'📘 Học kì 1',(MOTA[m.ma]||{})[1]||'')}${nut(2,'📗 Học kì 2',(MOTA[m.ma]||{})[2]||'')}${nut(0,'🎯 Cả năm','Ôn tổng hợp HK1 + HK2')}</div></div>`;
  }).join('');
}
function veChonDe(){clearInterval(dongHo);['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deChon'));taiMon()}
function resetCauDaLam(){
  if(!monHT)return;
  const pool=new Set(poolHK(monHT,hkHT)),r=doc('da_'+monHT,[]);
  luu('da_'+monHT,(Array.isArray(r)?r:[]).filter(x=>!pool.has(x)));
  batDau(monHT,hkHT);
}
async function batDau(ma,hk){
  clearInterval(dongHo);
  if(!MI[ma]){try{(await lay('/api/mon')).forEach(m=>{MI[m.ma]=m})}catch(e){}}
  monHT=ma;hkHT=(hk===undefined?hkHT:(hk||0));
  const rawDa=doc('da_'+ma,[]);
  const da=Array.isArray(rawDa)?rawDa.filter(n=>Number.isInteger(n)&&n>=0):[];
  const d=await lay('/api/de/'+ma+'?hk='+hkHT+'&da='+da.join(',')+'&_='+Date.now());
  de=d.cau||[];
  if(!de.length){alert('Phần này chưa có câu hỏi.');return}
  const ids=de.map(c=>c.id),pool=new Set(poolHK(ma,hkHT));
  luu('da_'+ma,d.het_vong?da.filter(x=>!pool.has(x)).concat(ids):[...new Set(da.concat(ids))]);
  const nhanVong=d.het_vong?' · vòng mới':` · còn ${d.con_lai} câu chưa làm`;
  $('tenMon').textContent=d.icon+' '+d.ten+(hkHT?' · Học kì '+hkHT:' · Cả năm')+nhanVong;
  $('dsCau').innerHTML=de.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="c${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dsCau input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));
    tienDo();});
  tienDo();
  conLai=d.thoi_gian*60;gio();
  dongHo=setInterval(()=>{conLai--;gio();if(conLai<=0){nopBai();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deLam'));scrollTo(0,0);
}
async function nopBai(){
  clearInterval(dongHo);
  const tl=de.map((c,i)=>{const r=document.querySelector(`input[name=c${i}]:checked`);return{id:c.id,chon:r?+r.value:-1}});
  const kq=await post('/api/cham',{mon:monHT,tra_loi:tl});
  $('kqMon').textContent='Kết quả môn '+kq.ten;
  $('kqDiem').textContent=kq.diem;
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('kqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('kqDiem').style.color=mau;
  $('kqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('kqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}💡 ${c.giai}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const ls=doc('ls10',[]);ls.unshift({mon:kq.ten+(hkHT?' · HK'+hkHT:' · Cả năm'),diem:kq.diem,luc:new Date().toLocaleString('vi-VN')});luu('ls10',ls.slice(0,50));
  ['deChon','deLam','deKq'].forEach(x=>$(x).classList.toggle('an',x!=='deKq'));scrollTo(0,0);
  if(kq.diem>=8)phaoHoa();
}
async function capNhatCheDo(){
  try{
    const r=await lay('/api/chat/trangthai'),e=$('chatCheDo');if(!e)return;
    e.textContent=r.can_dang_nhap?'🔒 Đăng nhập để dùng AI':(r.che_do==='ai'?'🟢 Đang dùng AI':'🟡 Chế độ offline (chưa bật AI)');
    e.title=r.ly_do||'';
  }catch(e){}
}

/* ================= ĐỀ THI ================= */
const LOAI_DE=[['gk1','📘 Giữa kì 1'],['ck1','📗 Cuối kì 1'],['gk2','📙 Giữa kì 2'],['ck2','📕 Cuối kì 2'],['ts10','🏆 Tuyển sinh 10']];
const MON_DE=[['all','Tất cả môn'],['toan','📐 Toán'],['van','📖 Ngữ văn'],['anh','🇬🇧 Tiếng Anh']];
let DT=[], dtLoai='gk1', dtMon='all', dtDe=null, dtIdCuoi=null, dtDong=null, dtCon=0;
function dtHien(id){['dtChon','dtLam','dtKq'].forEach(x=>$(x).classList.toggle('an',x!==id));scrollTo(0,0)}
async function taiDeThi(){try{DT=await lay('/api/dethi')}catch(e){DT=[]}veDtLoc();veDtDs()}
function dtChonLoai(k){dtLoai=k;veDtLoc();veDtDs()}
function dtChonMon(k){dtMon=k;veDtLoc();veDtDs()}
function veDtLoc(){
  $('dtLoai').innerHTML=LOAI_DE.map(([k,t])=>`<button type="button" class="nut ${k===dtLoai?'':'phu2'}" onclick="dtChonLoai('${k}')">${t} <small>(${DT.filter(d=>d.loai===k).length})</small></button>`).join('');
  $('dtMon').innerHTML=MON_DE.map(([k,t])=>`<button type="button" class="nut nho ${k===dtMon?'':'phu2'}" style="margin-top:0" onclick="dtChonMon('${k}')">${t}</button>`).join('');
}
function veDtDs(){
  const best=doc('dt_best',{});
  const ds=DT.filter(d=>d.loai===dtLoai&&(dtMon==='all'||d.mon===dtMon));
  ds.sort((a,b)=>(b.that-a.that)||a.id.localeCompare(b.id));
  $('dtDs').innerHTML=ds.length?ds.map(d=>`<div class="the mon dtThe" onclick="vaoThi('${d.id}')">
    <div class="ic" style="background:${MAU[d.mon]||'#e0e7ff'}">${d.icon}</div><h3 style="font-size:17px">${d.ten}</h3>
    <p>${d.that?'Đề thật · '+d.nguon:'Đề ôn luyện · '+d.nguon}</p>
    <div class="chips"><span class="chip">${d.so_cau} câu</span><span class="chip">⏰ ${d.thoi_gian} phút</span>${d.nam?`<span class="chip">${d.nam}</span>`:''}${d.that?'<span class="chip that">Đề thật</span>':''}</div>
    <div class="best">${best[d.id]!=null?'🏅 Điểm cao nhất: <b>'+best[d.id]+'</b>':'Chưa làm'}</div>
    <span class="chip">Vào thi →</span></div>`).join(''):'<p class="phu">Chưa có đề nào ở mục này.</p>';
}
async function vaoThi(id){
  let d;try{d=await lay('/api/dethi/'+encodeURIComponent(id))}catch(e){return alert('Không tải được đề.')}
  if(d.loi)return alert(d.loi);
  clearInterval(dtDong);dtDe=d;dtIdCuoi=id;
  $('dtTen').textContent=d.ten;
  $('dtCauDs').innerHTML=d.cau.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi}</h4>`+
    c.lua_chon.map((l,j)=>`<label class="opt"><input type="radio" name="t${i}" value="${j}"><span class="kt">${'ABCD'[j]}</span>${l}</label>`).join('')+'</div>').join('');
  document.querySelectorAll('#dtCauDs input').forEach(r=>r.onchange=()=>{
    document.querySelectorAll(`input[name=${r.name}]`).forEach(x=>x.parentElement.classList.toggle('chon',x.checked));dtTien()});
  dtTien();dtCon=d.thoi_gian*60;dtGioHT();
  dtDong=setInterval(()=>{dtCon--;dtGioHT();if(dtCon<=0){nopDeThi();alert('⏰ Hết giờ! Bài đã được nộp tự động.')}},1000);
  dtHien('dtLam');
}
function dtTien(){
  const n=document.querySelectorAll('#dtCauDs input:checked').length,t=dtDe?dtDe.cau.length:0;
  $('dtTienDo').style.width=(t?n/t*100:0)+'%';$('dtDaLam').textContent=`${n}/${t} câu`;
}
function dtGioHT(){const m=Math.floor(dtCon/60),s=dtCon%60;$('dtGio').textContent=`⏰ ${m}:${String(s).padStart(2,'0')}`}
function thoatDeThi(){if(!confirm('Thoát và bỏ bài đang làm?'))return;clearInterval(dtDong);dtDe=null;veDtDs();dtHien('dtChon')}
async function nopDeThi(){
  clearInterval(dtDong);
  const d0=dtDe;if(!d0)return;dtDe=null;
  const tl=d0.cau.map((c,i)=>{const r=document.querySelector(`input[name=t${i}]:checked`);return r?+r.value:-1});
  let kq;try{kq=await post('/api/dethi/cham',{id:d0.id,tra_loi:tl})}catch(e){dtDe=d0;return alert('Không nộp được bài, hãy thử lại.')}
  if(kq.loi)return alert(kq.loi);
  const mau=kq.diem>=8?'#10b981':kq.diem>=5?'#f59e0b':'#ef4444';
  $('dtKqTen').textContent=kq.ten;$('dtKqDiem').textContent=kq.diem;$('dtKqDiem').style.color=mau;
  $('dtKqVong').style.background=`conic-gradient(${mau} ${kq.diem*36}deg,#e2e8f0 0)`;
  $('dtKqNx').textContent=`Đúng ${kq.dung}/${kq.tong} câu — `+(kq.diem>=9?'Xuất sắc! 🏆':kq.diem>=7?'Khá tốt! 👍':kq.diem>=5?'Đạt, cần ôn thêm 📚':'Cố gắng hơn nhé 💪');
  kqCuoi=kq.chi_tiet;
  $('dtKqCt').innerHTML=kq.chi_tiet.map((c,i)=>`<div class="the q"><h4>Câu ${i+1}. ${tagHK(c.hk)} ${c.hoi} ${c.chon===c.dap_an?'✅':'❌'}</h4>`+
    c.lua_chon.map((l,j)=>`<div class="opt ${j===c.dap_an?'dung':(j===c.chon?'sai':'')}"><span class="kt">${'ABCD'[j]}</span>${l}</div>`).join('')+
    `<div class="giai">${c.chon===-1?'⚠️ Bạn chưa chọn đáp án. ':''}${c.giai?'💡 '+c.giai:'Đáp án đúng: '+'ABCD'[c.dap_an]}</div>
    <button class="nut phu2 nho" onclick="hoiCau(${i})">🤖 Nhờ AI giải thích kỹ hơn</button></div>`).join('');
  const best=doc('dt_best',{});if(best[d0.id]==null||kq.diem>best[d0.id])best[d0.id]=kq.diem;luu('dt_best',best);
  const ls=doc('ls10',[]);ls.unshift({mon:kq.ten,diem:kq.diem,luc:new Date().toLocaleString('vi-VN')});luu('ls10',ls.slice(0,50));
  dtHien('dtKq');if(kq.diem>=8)phaoHoa();
}

/* ================= ĐỘNG TỪ BẤT QUY TẮC ================= */
let VB=[], vbNhom='all', vbThuoc=new Set(), vbQDs=[];
const NHOM_VB=['A-A-A','A-B-A','A-B-B','A-A-B','A-B-C'];
const f1=s=>String(s).split('/')[0].trim();
function dangVB(v){const a=f1(v.v1),b=f1(v.v2),c=f1(v.v3);return a===b&&b===c?'A-A-A':a===c?'A-B-A':b===c?'A-B-B':a===b?'A-A-B':'A-B-C'}
async function taiVB(){
  try{VB=(await lay('/api/dongtu')).map(v=>Object.assign(v,{dang:dangVB(v)}))}catch(e){VB=[]}
  const r=doc('dongtu',[]);vbThuoc=new Set(Array.isArray(r)?r:[]);
  veVB();
}
function vbChonNhom(k){vbNhom=k;veVB()}
function veVB(){
  if(!$('vbBody'))return;
  const chips=[['all','Tất cả',VB.length]].concat(NHOM_VB.map(k=>[k,k,VB.filter(v=>v.dang===k).length]),
    [['chua','⏳ Chưa thuộc',VB.filter(v=>!vbThuoc.has(v.v1)).length],['thuoc','✅ Đã thuộc',VB.filter(v=>vbThuoc.has(v.v1)).length]]);
  $('vbNhom').innerHTML=chips.map(([k,t,n])=>`<button type="button" class="nut nho ${k===vbNhom?'':'phu2'}" style="margin-top:0" onclick="vbChonNhom('${k}')">${t} <small>(${n})</small></button>`).join('');
  const q=$('vbTim').value.trim().toLowerCase();
  const ds=VB.filter(v=>{
    if(vbNhom==='thuoc'&&!vbThuoc.has(v.v1))return false;
    if(vbNhom==='chua'&&vbThuoc.has(v.v1))return false;
    if(NHOM_VB.indexOf(vbNhom)>=0&&v.dang!==vbNhom)return false;
    return !q||(v.v1+' '+v.v2+' '+v.v3+' '+v.nghia).toLowerCase().includes(q);
  });
  $('vbBody').innerHTML=ds.length?ds.map(v=>`<tr class="${vbThuoc.has(v.v1)?'thuoc':''}">
    <td><input type="checkbox" aria-label="Đã thuộc ${v.v1}" ${vbThuoc.has(v.v1)?'checked':''} onchange="vbDoi('${v.v1}',this.checked)"></td>
    <td class="v1">${v.v1}<button type="button" class="loa2" aria-label="Nghe ${v.v1}" onclick="vbNghe('${v.v1}')">🔊</button></td>
    <td class="k cc">${v.v2.replace(/\//g,' / ')}</td><td class="k cc">${v.v3.replace(/\//g,' / ')}</td>
    <td class="cc">${v.nghia}</td><td><span class="dang">${v.dang}</span></td></tr>`).join(''):'<tr><td colspan="6" style="text-align:center;color:var(--mo);padding:24px">Không tìm thấy động từ phù hợp.</td></tr>';
  $('vbTong').textContent=VB.length;$('vbThuoc').textContent=VB.filter(v=>vbThuoc.has(v.v1)).length;
  $('vbCon').textContent=VB.length-VB.filter(v=>vbThuoc.has(v.v1)).length;
  $('vbBang').classList.toggle('che',$('vbChe').checked);
}
function vbDoi(v1,on){if(on)vbThuoc.add(v1);else vbThuoc.delete(v1);luu('dongtu',[...vbThuoc]);veVB()}
function vbNghe(v1){
  const v=VB.find(x=>x.v1===v1);if(!v)return;
  const t=s=>s.replace(/\//g,' or ');
  noi(v.v1+'. '+t(v.v2)+'. '+t(v.v3),0.8);
}
function quizVB(){
  const chua=VB.filter(v=>!vbThuoc.has(v.v1)),nguon=chua.length>=10?chua:VB;
  vbQDs=nguon.slice().sort(()=>Math.random()-.5).slice(0,10);
  $('vbQDs').innerHTML=vbQDs.map((v,i)=>`<div class="vbQ"><b>${i+1}. ${v.v1}</b><span style="color:var(--mo)">(${v.nghia})</span>
    <input type="text" id="vq2_${i}" placeholder="V2" autocomplete="off" autocapitalize="off" spellcheck="false">
    <input type="text" id="vq3_${i}" placeholder="V3" autocomplete="off" autocapitalize="off" spellcheck="false"><span id="vqk_${i}"></span></div>`).join('');
  $('vbQKq').textContent='';$('vbQuiz').classList.remove('an');$('vbQuiz').scrollIntoView({behavior:'smooth',block:'start'});
}
function dongQuizVB(){$('vbQuiz').classList.add('an')}
const okVB=(nhap,dapan)=>{const n=String(nhap||'').trim().toLowerCase();return n!==''&&String(dapan).toLowerCase().split('/').map(s=>s.trim()).indexOf(n)>=0};
function chamVB(){
  let d=0;
  vbQDs.forEach((v,i)=>{
    const a=okVB($('vq2_'+i).value,v.v2),b=okVB($('vq3_'+i).value,v.v3);
    $('vqk_'+i).innerHTML=(a&&b)?' ✅':` ❌ <span class="tu d">${v.v2.replace(/\//g,' / ')}</span><span class="tu d">${v.v3.replace(/\//g,' / ')}</span>`;
    if(a&&b){d++;vbThuoc.add(v.v1)}
  });
  luu('dongtu',[...vbThuoc]);
  $('vbQKq').innerHTML=`🎯 Đúng cả V2 và V3: <b>${d}/${vbQDs.length}</b> — những từ đúng đã được đánh dấu "đã thuộc".`;
  veVB();if(vbQDs.length&&d===vbQDs.length)phaoHoa();
}

/* ================= DỰNG GIAO DIỆN MỚI VÀO TRANG CŨ ================= */
function dungGiaoDien(){
  ham('nav',()=>{
    const nav=$q('.nav'),tabs=document.createElement('div');tabs.className='tabs';
    [...nav.querySelectorAll('.tab')].forEach(b=>tabs.appendChild(b));
    const tao=(t,txt)=>{const b=document.createElement('button');b.className='tab';b.dataset.t=t;b.textContent=txt;b.onclick=()=>window.moTab(t);return b};
    tabs.insertBefore(tao('dethi','🏆 Đề thi'),tabs.querySelector('.tab[data-t="nghe"]'));
    const tNoi=tabs.querySelector('.tab[data-t="noi"]'),tVb=tao('dongtu','📒 Động từ BQT');
    if(tNoi)tNoi.after(tVb);else tabs.appendChild(tVb);
    nav.appendChild(tabs);
    const tk=document.createElement('button');tk.id='tkNut';tk.className='tab dnNut';tk.textContent='🔐 Đăng nhập';tk.onclick=nutTaiKhoan;nav.appendChild(tk);
  });
  ham('home',()=>{
    const grid=$q('#home .luoi'),ai=[...grid.children].find(e=>/moChat/.test(e.getAttribute('onclick')||''))||null;
    const the=(ic,bg,ten,mota,js)=>{const d=document.createElement('div');d.className='the mon';d.setAttribute('onclick',js);
      d.innerHTML=`<div class="ic" style="background:${bg}">${ic}</div><h3>${ten}</h3><p>${mota}</p>`;return d};
    grid.insertBefore(the('🏆','#fef3c7','Đề thi','Đề giữa kì, cuối kì lớp 9 và đề tuyển sinh 10',"moTab('dethi')"),ai);
    grid.insertBefore(the('📒','#e0f2fe','Động từ bất quy tắc','Bảng V1 – V2 – V3, nghe phát âm, tự kiểm tra',"moTab('dongtu')"),ai);
    const h1=$q('#home .hero h1'),c=document.createElement('div');c.id='chaoHero';c.className='chaoHero an';h1.parentNode.insertBefore(c,h1);
  });
  ham('lythuyet',()=>{
    const d=document.createElement('div');d.className='monTab';d.id='ltHk';
    d.innerHTML=[[0,'Cả năm'],[1,'📘 Học kì 1'],[2,'📗 Học kì 2']].map(([h,t])=>`<button type="button" class="nut nho ${h===hkLT?'':'phu2'}" style="margin-top:0" data-h="${h}" onclick="chonHkLT(${h})">${t}</button>`).join('');
    $('ltTab').after(d);$('ltTim').oninput=veLT;
  });
  ham('luyende',()=>{const p=$q('#deChon .phu');if(p)p.textContent='Chọn Học kì 1, Học kì 2 hoặc Cả năm để chỉ làm những câu bạn đã học. Mỗi lần làm ưu tiên câu chưa làm và đảo thứ tự; hết giờ sẽ tự nộp bài.'});
  ham('trang moi',()=>{
    $q('.wrap').insertAdjacentHTML('beforeend',`
<section class="trang" id="dethi">
  <div id="dtChon">
    <h2 class="tt">🏆 Đề thi</h2>
    <p class="phu">Đề giữa kì, cuối kì lớp 9 và đề tuyển sinh 10. Làm như thi thật: bấm giờ, nộp bài, xem lời giải.</p>
    <div class="monTab" id="dtLoai"></div>
    <div class="monTab" id="dtMon"></div>
    <div class="bao info">ℹ️ <b>Đề ôn luyện</b> được ghép tự động từ ngân hàng câu hỏi theo từng học kì (không phải đề gốc của trường hay sở). Muốn thêm <b>đề thật</b>, bỏ file đề vào thư mục <code>de_thi</code> (có sẵn file mẫu trong đó).</div>
    <div class="luoi" id="dtDs"></div>
  </div>
  <div id="dtLam" class="an">
    <div class="bar"><b id="dtTen"></b><div class="tien"><div id="dtTienDo"></div></div><span id="dtDaLam" class="chip"></span><span class="gio" id="dtGio"></span>
      <button type="button" class="nut phu2 nho" style="margin-top:0" onclick="thoatDeThi()">Thoát</button></div>
    <div id="dtCauDs"></div>
    <div style="text-align:center;margin-top:10px"><button class="nut" onclick="nopDeThi()">📮 Nộp bài</button></div>
  </div>
  <div id="dtKq" class="an">
    <div class="the" style="text-align:center">
      <h2 id="dtKqTen" style="margin:0"></h2>
      <div class="vong" id="dtKqVong"><div id="dtKqDiem"></div></div>
      <p id="dtKqNx" style="font-size:18px;font-weight:600"></p>
      <div class="dk"><button class="nut" onclick="vaoThi(dtIdCuoiHT())">🔁 Làm lại đề này</button><button class="nut phu2" onclick="veDtDs();dtHien('dtChon')">📋 Chọn đề khác</button></div>
    </div>
    <h3>Đáp án & lời giải</h3><div id="dtKqCt"></div>
  </div>
</section>
<section class="trang" id="dongtu">
  <h2 class="tt">📒 Bảng động từ bất quy tắc</h2>
  <p class="phu">Tra cứu, nghe phát âm, che cột để tự kiểm tra và đánh dấu những động từ đã thuộc.</p>
  <div class="thongke">
    <div class="the"><b id="vbTong">0</b>Động từ trong bảng</div>
    <div class="the"><b id="vbThuoc">0</b>Đã thuộc</div>
    <div class="the"><b id="vbCon">0</b>Còn lại</div>
  </div>
  <div class="the" style="margin-bottom:16px">
    <input class="timkiem" id="vbTim" placeholder="🔍 Tìm động từ... (vd: go, went, đi)" autocomplete="off">
    <div class="monTab" id="vbNhom" style="margin-bottom:10px"></div>
    <div class="dk" style="justify-content:flex-start">
      <label style="display:flex;gap:8px;align-items:center;font-weight:600;cursor:pointer"><input type="checkbox" id="vbChe" style="width:18px;height:18px;accent-color:#6366f1">🙈 Che V2, V3 và nghĩa để tự kiểm tra (bấm vào ô mờ để xem)</label>
      <button type="button" class="nut hong nho" style="margin-top:0" onclick="quizVB()">🎯 Kiểm tra nhanh 10 từ</button>
    </div>
  </div>
  <div class="the an" id="vbQuiz" style="margin-bottom:16px">
    <h3 style="margin-top:0">🎯 Kiểm tra nhanh: viết V2 và V3</h3>
    <p class="phu" style="margin-bottom:6px">Nếu có hai cách viết (vd: learnt / learned), điền cách nào cũng được.</p>
    <div id="vbQDs"></div>
    <div class="dk" style="justify-content:flex-start;margin-top:14px"><button type="button" class="nut" onclick="chamVB()">✅ Nộp và chấm</button><button type="button" class="nut phu2" onclick="dongQuizVB()">Đóng</button></div>
    <p id="vbQKq" style="font-size:17px;font-weight:600"></p>
  </div>
  <div class="the" style="padding:0;overflow:hidden">
    <div style="overflow:auto;max-height:70vh">
      <table class="vbBang" id="vbBang"><thead><tr><th>Thuộc</th><th>V1 · nguyên mẫu</th><th>V2 · quá khứ</th><th>V3 · quá khứ phân từ</th><th>Nghĩa</th><th>Dạng</th></tr></thead><tbody id="vbBody"></tbody></table>
    </div>
  </div>
  <div class="the" style="margin-top:18px"><h3 style="margin-top:0">💡 Mẹo nhớ theo dạng</h3>
    <ul class="vbLegend">
      <li><span class="dang">A-A-A</span> Ba dạng giống nhau: cut – cut – cut, put – put – put, hit – hit – hit</li>
      <li><span class="dang">A-B-A</span> V1 giống V3: come – came – come, run – ran – run, become – became – become</li>
      <li><span class="dang">A-B-B</span> V2 giống V3: buy – bought – bought, teach – taught – taught, make – made – made</li>
      <li><span class="dang">A-A-B</span> V1 giống V2: beat – beat – beaten</li>
      <li><span class="dang">A-B-C</span> Ba dạng khác nhau: go – went – gone, see – saw – seen, write – wrote – written</li>
    </ul></div>
</section>`);
    $('vbTim').oninput=veVB;$('vbChe').onchange=veVB;
    $('vbBody').addEventListener('click',e=>{const td=e.target.closest&&e.target.closest('td.cc');if(td&&$('vbChe').checked)td.classList.toggle('lo')});
  });
  ham('auth',()=>{dungAuth();dungTaiKhoan()});
  document.addEventListener('keydown',e=>{
    if(e.key!=='Escape')return;
    const t=$('tkLop');if(t&&!t.classList.contains('an'))return dongTaiKhoan();
    const a=$('authLop');if(a&&!a.classList.contains('an'))dungKhach();
  });
}
const dtIdCuoiHT=()=>dtIdCuoi;

/* ================= ĐƯA RA NGOÀI ĐỂ HTML VÀ SCRIPT CŨ GỌI ĐƯỢC ================= */
Object.assign(window,{luu,doc,moTab,chonHkLT,veLT,taiMon,veChonDe,resetCauDaLam,batDau,nopBai,capNhatCheDo,
  nutTaiKhoan,dungKhach,dongAuth,datCheDoAuth,doiMK,moTaiKhoan,dongTaiKhoan,huyLienKet,dongBoNgay,dangXuat,
  dtChonLoai,dtChonMon,veDtDs,dtHien,vaoThi,nopDeThi,thoatDeThi,dtIdCuoiHT,
  vbChonNhom,vbDoi,vbNghe,quizVB,dongQuizVB,chamVB});

/* ================= KHỞI ĐỘNG ================= */
dungGiaoDien();
khoiDong().then(()=>{
  ham('lichSu',()=>{lichSuChat=doc('chat10',[])});
  ham('chat',()=>{veChat();capNhatCheDo()});
  ham('boot',()=>{
    if(window.__BOOT_ORIG)window.__BOOT_ORIG();
    else{taiLT();taiMon();taiNghe();taiNoi();capNhatTK();setTimeout(taiMon,800)}
  });
  taiDeThi();taiVB();
});
})();
"""

_DA_GAN = False


def gan_vao(g):
    """Gắn mọi thứ vào file chính. `g` là globals() của thi_vao_10.py."""
    global _DA_GAN
    if _DA_GAN:
        return
    _DA_GAN = True
    try:
        import sys
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    # 1) dữ liệu câu hỏi: gán học kì, sửa câu xếp nhầm môn
    chuyen, trung = chuan_hoa_ngan_hang(g["CAU_HOI"])
    # 2) dựng đề thi
    so_on, so_ngoai, canh_bao = xay_dung_de_thi(g["CAU_HOI"])
    # 3) máy chủ: thêm đường dẫn mới, giữ nguyên các đường dẫn cũ
    lop = g["XuLy"]
    get_goc, post_goc = lop.do_GET, lop.do_POST

    def do_GET(self):
        if not _xu_ly_get(self, g):
            get_goc(self)

    def do_POST(self):
        if not _xu_ly_post(self, g):
            post_goc(self)

    lop.do_GET, lop.do_POST = do_GET, do_POST
    # 4) trợ lý AI: phải đăng nhập + giới hạn số lượt
    chat_goc = g["xu_ly_chat"]

    def xu_ly_chat_moi(du_lieu, *a, **kw):
        nguoi = getattr(_TLS, "nguoi", None)
        duoc, _ = g["co_ai"]()
        if duoc:
            if YEU_CAU_DANG_NHAP_AI and not nguoi:
                cau = ""
                for m in reversed(du_lieu.get("messages", [])):
                    if m.get("role") == "user" and isinstance(m.get("content"), str):
                        cau = m["content"]
                        break
                return {"reply": "🔒 Hãy **đăng nhập** (nút ở góc trên bên phải) để dùng trợ lý AI nhé!\n\n"
                                 + g["tra_loi_offline"](cau), "che_do": "offline"}
            if _het_luot_ai(nguoi["id"] if nguoi else "khach"):
                return {"reply": "⏳ Bạn đã hỏi AI khá nhiều trong 1 giờ qua. Nghỉ một lát rồi hỏi tiếp nhé!",
                        "che_do": "offline"}
        return chat_goc(du_lieu, *a, **kw)

    g["xu_ly_chat"] = xu_ly_chat_moi
    # 5) giao diện: chèn CSS + JS vào trang
    h = g["HTML"]
    dong_boot = "taiLT(); taiMon(); taiNghe(); taiNoi(); capNhatTK();"
    if dong_boot in h:
        h = h.replace(dong_boot, "window.__BOOT_ORIG = function(){ " + dong_boot + " };", 1)
    h = h.replace("</head>", "<style>\n" + CSS_MO_RONG + "\n</style>\n</head>", 1)
    h = h.replace("</body>", "<script>\n" + JS_MO_RONG + "\n</script>\n</body>", 1)
    g["HTML"] = h

    print("  ➕ Mở rộng: đã bật Tài khoản, Đề thi, Động từ bất quy tắc, chia Học kì")
    print("     • Đăng nhập Google: " + ("BẬT" if google_client_id() else "chưa cấu hình (xem hướng dẫn trên màn hình đăng nhập)"))
    print("     • Đề thi: %d đề ôn luyện + %d đề thật (thư mục de_thi)" % (so_on, so_ngoai))
    if chuyen or trung:
        print("     • Đã chuyển %d câu Toán nằm nhầm trong Ngữ văn sang môn Toán (bỏ %d câu trùng)" % (chuyen, trung))
    for cb in canh_bao:
        print("     ⚠️ de_thi/" + cb)