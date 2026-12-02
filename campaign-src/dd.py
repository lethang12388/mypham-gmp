from common import *
X=[]
def a(d,s,lab,ic,T,H,P,U,S,A,K,F,src,tag,W=None,R=None):
    X.append(dict(d=d,s=s,lab=lab,ic=ic,T=T,H=H,P=P,U=U,S=S,A=A,K=K,F=F,src=src,tag=tag,W=W,R=R))
L1,L2,L3,L4,L5,LR="UỐNG NƯỚC ĐÚNG","HẤP THU & LIỀU DÙNG","DINH DƯỠNG CƠ QUAN","TÂM TRÍ & TỈNH TÁO","THEO ĐỘ TUỔI","NHÌN LẠI TUẦN"
ODS="Văn phòng Thực phẩm bổ sung, Viện Y tế Quốc gia Hoa Kỳ (NIH ODS)"

# ===== TUẦN 1: NƯỚC =====
a(1,1,L1,"water","Mỗi ngày cơ thể cần bao nhiêu nước – và không phải tất cả đến từ ly nước",
 "Bạn có đang ép mình uống 3 lít nước mỗi ngày vì một lời khuyên trên mạng?",
 ["Cả ngày bận, tối mới nhớ ra chưa uống nước","Hay mệt, đau đầu nhẹ vào buổi chiều","Nghe mỗi người khuyên một con số khác nhau"],
 "uống dồn thật nhiều một lúc, hoặc chỉ uống khi thấy khát.",
 ["Cơ quan An toàn Thực phẩm châu Âu (EFSA) đưa ra mức nước đủ cho phụ nữ trưởng thành khoảng 2,0 lít/ngày và nam khoảng 2,5 lít/ngày – tính cả nước từ đồ uống và thức ăn.",
  "Khoảng 80% đến từ đồ uống, 20% từ thức ăn như canh, rau, trái cây. Nhu cầu tăng khi trời nóng, vận động, mang thai, cho con bú."],
 ["Chia nước thành nhiều lần trong ngày, mỗi lần một ly","Bữa ăn có canh, rau, trái cây cũng là nguồn nước","Uống thêm khi trời nóng, đổ mồ hôi nhiều"],
 "uống đều đặn trong ngày, điều chỉnh theo thời tiết và vận động; người bệnh tim, thận nên hỏi bác sĩ về lượng nước phù hợp.",
 "Phụ nữ cần khoảng 2 lít nước/ngày – tính cả nước trong thức ăn.",
 "EFSA – Dietary reference values for water (2010)","#UongDuNuoc")

a(1,2,L1,"drop","Nhìn màu nước tiểu – cách tự kiểm tra cơ thể đủ nước đơn giản nhất",
 "Không cần app, không cần đếm ly – cơ thể đã có sẵn \"đèn báo\" thiếu nước.",
 ["Nước tiểu vàng sẫm, có mùi nồng","Ít đi tiểu dù đã qua nửa ngày","Môi khô, mệt, khó tập trung"],
 "chỉ nhìn vào số ly đã uống mà không để ý cơ thể báo gì.",
 ["Theo Dịch vụ Y tế Quốc gia Anh (NHS), nước tiểu màu vàng nhạt, trong là dấu hiệu cơ thể đủ nước; vàng sẫm, mùi nồng là dấu hiệu cần uống thêm.",
  "Một số vitamin (như vitamin B2) và thuốc có thể làm nước tiểu đổi màu, nên cần kết hợp với cảm giác khát và tần suất đi tiểu."],
 ["Quan sát màu nước tiểu buổi sáng và buổi chiều","Vàng sẫm: uống thêm 1–2 ly trong vài giờ tới","Đặt bình nước trong tầm mắt ở bàn làm việc"],
 "dùng màu nước tiểu làm chỉ dấu hằng ngày; nếu khát nhiều, tiểu nhiều bất thường nên đi khám.",
 "Nước tiểu vàng nhạt, trong là dấu hiệu cơ thể đủ nước.",
 "NHS – Dehydration","#MauNuocTieu")

a(2,1,L1,"flask","Đun sôi nước thế nào cho đúng? Sôi sùng sục 1 phút",
 "Nước vừa sủi tăm đã tắt bếp – đã đủ để diệt vi khuẩn chưa?",
 ["Nhà dùng nước giếng, nước máy cũ","Hệ thống lọc không ổn định","Tắt bếp ngay khi nghe ấm reo"],
 "đun đến khi nghe tiếng reo là tắt, hoặc để nước đun sôi trong ấm cả tuần.",
 ["Trung tâm Kiểm soát và Phòng ngừa Dịch bệnh Hoa Kỳ (CDC) khuyến nghị đun nước sôi sùng sục (bọt lớn liên tục) trong 1 phút để diệt vi khuẩn, virus, ký sinh trùng.",
  "Lưu ý quan trọng: đun sôi KHÔNG loại bỏ được hóa chất, kim loại nặng như asen. Nước giếng khoan nên được xét nghiệm và xử lý phù hợp."],
 ["Đun đến khi sôi sùng sục, giữ thêm 1 phút","Để nguội, đựng trong bình sạch có nắp","Dùng hết trong 1–2 ngày, rửa bình thường xuyên"],
 "nước nghi nhiễm bẩn thì đun sôi 1 phút; nước nghi nhiễm hóa chất cần xét nghiệm và lọc phù hợp, không chỉ đun sôi.",
 "Đun sôi sùng sục 1 phút diệt vi sinh – nhưng không loại bỏ hóa chất.",
 "CDC – Boil Water Advisory","#DunSoiNuoc")

a(2,2,L1,"bottle","Lõi lọc nước quá hạn: từ \"lá chắn\" thành nơi tích tụ bẩn",
 "Lần cuối bạn thay lõi lọc nước ở nhà là khi nào?",
 ["Máy lọc lắp đã lâu, chưa thay lõi","Nước có mùi lạ, chảy chậm","Không nhớ lịch thay lõi"],
 "dùng máy lọc cho đến khi nước chảy yếu mới nghĩ đến thay lõi.",
 ["Lõi lọc giữ lại cặn bẩn và vi sinh vật. Khi dùng quá thời hạn, lõi bão hòa, giảm hiệu quả lọc và có thể trở thành nơi vi khuẩn phát triển.",
  "CDC khuyên bảo trì và thay lõi lọc đúng theo hướng dẫn của nhà sản xuất – mỗi loại lõi có thời hạn khác nhau."],
 ["Ghi ngày thay lõi lên thân máy hoặc lịch điện thoại","Đọc sách hướng dẫn: mỗi lõi thay sau bao lâu, bao nhiêu lít","Vệ sinh vòi, bình chứa định kỳ"],
 "thay lõi đúng lịch nhà sản xuất; máy lọc không thay lõi có thể kém an toàn hơn bạn nghĩ.",
 "Lõi lọc phải thay đúng hạn – lõi bão hòa giảm hiệu quả lọc.",
 "CDC – A Guide to Drinking Water Treatment and Sanitation; hướng dẫn nhà sản xuất","#LoiLocNuoc")

a(3,1,L1,"clock","Uống nước khi nào? Đừng đợi đến lúc khát",
 "Khát là tín hiệu – nhưng với người lớn tuổi, tín hiệu này có thể đến muộn.",
 ["Uống dồn 1 lít buổi tối","Sáng dậy không uống gì đến trưa","Bố mẹ lớn tuổi ít khi kêu khát"],
 "chỉ uống khi khát hoặc uống dồn trước khi ngủ.",
 ["Cảm giác khát giảm dần theo tuổi, nên người cao tuổi có nguy cơ thiếu nước cao hơn dù không thấy khát.",
  "Uống dồn nhiều trước khi ngủ có thể khiến thức dậy đi tiểu, ảnh hưởng giấc ngủ."],
 ["1 ly sau khi thức dậy, 1 ly trước mỗi bữa","Mỗi 1–2 giờ làm việc uống vài ngụm","Nhắc bố mẹ lớn tuổi uống nước theo giờ"],
 "uống rải đều suốt ngày; giảm lượng vào 1–2 giờ trước khi ngủ.",
 "Cảm giác khát giảm theo tuổi – người lớn tuổi nên uống theo giờ.",
 "NHS – Dehydration; tài liệu lão khoa về điều hòa nước","#UongNuocDungLuc")

a(3,2,L1,"bottle","Bình nước mang theo: rửa mỗi ngày hay mỗi tuần?",
 "Bình nước bạn mang đi làm – lần cuối được rửa bằng xà phòng là khi nào?",
 ["Chỉ tráng nước rồi rót đầy lại","Để bình nhựa trong xe nắng nóng","Nắp, ống hút có vệt nhớt"],
 "tráng sơ bằng nước rồi dùng tiếp nhiều ngày.",
 ["Miệng, nắp, ống hút là nơi vi khuẩn từ miệng và tay dễ bám lại, tạo màng nhớt nếu không rửa.",
  "Chai nhựa dùng một lần không thiết kế để rửa và tái sử dụng lâu dài; nhiệt độ cao làm nhựa dễ biến dạng."],
 ["Rửa bình, nắp, ống hút bằng nước rửa chén mỗi ngày","Dùng cọ cho các khe, để khô tự nhiên","Không để chai nhựa trong xe nắng nóng"],
 "rửa bình mỗi ngày như rửa chén bát; chọn bình dễ tháo rửa.",
 "Rửa bình nước mỗi ngày – đặc biệt nắp và ống hút.",
 "Hướng dẫn vệ sinh an toàn thực phẩm tại nhà","#BinhNuocSach")

a(4,1,L1,"drop","Một ly trà sữa có thể đã gần chạm mức đường WHO khuyên cho cả ngày",
 "Bạn có tính ly trà sữa chiều nay vào lượng đường hôm nay không?",
 ["Mỗi chiều một ly trà sữa, nước ngọt","Chọn \"ít đường\" nhưng vẫn rất ngọt","Hay thèm ngọt, mệt sau khi uống"],
 "nghĩ đồ uống không \"tính\" vì không phải là ăn.",
 ["Tổ chức Y tế Thế giới (WHO) khuyến nghị đường tự do dưới 10% năng lượng mỗi ngày, tốt hơn là dưới 5% (khoảng 25 g, tương đương 6 thìa cà phê).",
  "Đường tự do gồm đường thêm vào đồ ăn uống và đường trong mật ong, siro, nước ép. Đồ uống ngọt là nguồn đường tự do lớn."],
 ["Chọn size nhỏ, mức đường thấp nhất","Đổi dần sang trà không đường, nước lọc có lát chanh","Đặt quy tắc: đồ uống ngọt tối đa 1–2 lần/tuần"],
 "giảm đồ uống có đường là cách đơn giản để giảm đường tự do, theo WHO.",
 "WHO khuyên đường tự do dưới 10% năng lượng, tốt hơn dưới 5% (~25 g).",
 "WHO – Guideline: Sugars intake for adults and children (2015)","#DuongTrongDoUong")

a(4,2,L1,"leaf","Nước ép hay ăn nguyên trái? Cùng một trái cam, hai tác động khác nhau",
 "Một ly nước cam cần 3–4 trái – bạn có ăn nổi 4 trái cam một lúc không?",
 ["Uống nước ép mỗi sáng thay trái cây","Nghĩ nước ép \"healthy\" nên uống thoải mái","Ít ăn trái cây nguyên quả"],
 "thay hoàn toàn trái cây bằng nước ép.",
 ["Theo WHO, đường trong nước ép trái cây được tính là đường tự do, trong khi đường trong trái cây nguyên quả thì không.",
  "Ăn nguyên quả giữ được chất xơ, giúp no lâu hơn và đường hấp thu chậm hơn so với uống nước ép."],
 ["Ưu tiên ăn trái cây nguyên quả, cả phần cùi, múi","Nếu uống nước ép, dùng ly nhỏ, không thêm đường","Xay sinh tố giữ cả bã thay vì ép lấy nước"],
 "ăn trái cây nguyên quả là cách tốt hơn để nhận chất xơ và vitamin.",
 "Đường trong nước ép là đường tự do – trái cây nguyên quả thì không.",
 "WHO – Guideline: Sugars intake for adults and children (2015)","#NuocEpTraiCay")

a(5,1,L1,"clock","Cà phê bao nhiêu là vừa? Con số 400 mg caffeine",
 "Ly cà phê thứ ba trong ngày – đang giúp bạn tỉnh táo hay lấy mất giấc ngủ tối nay?",
 ["Sáng cà phê, chiều trà, tối nước tăng lực","Khó ngủ, tim đập nhanh","Bỏ cà phê một ngày là đau đầu"],
 "uống thêm cà phê mỗi khi mệt, kể cả buổi chiều muộn.",
 ["Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) cho biết khoảng 400 mg caffeine/ngày (khoảng 4–5 ly cà phê pha) thường không gây hại cho người lớn khỏe mạnh – nhưng mức chịu đựng mỗi người khác nhau.",
  "Caffeine có thể còn tác động nhiều giờ sau khi uống, nên uống buổi chiều muộn dễ ảnh hưởng giấc ngủ."],
 ["Đếm tổng caffeine: cà phê, trà, nước tăng lực, trà sữa","Ngừng caffeine sau khoảng 2–3 giờ chiều nếu khó ngủ","Giảm dần từng ly để tránh đau đầu khi cắt đột ngột"],
 "phụ nữ mang thai, người bệnh tim, rối loạn lo âu nên hỏi bác sĩ về lượng caffeine phù hợp.",
 "FDA: khoảng 400 mg caffeine/ngày thường an toàn với người lớn khỏe mạnh.",
 "FDA – Spilling the Beans: How Much Caffeine is Too Much?","#CaffeineVuaDu")

a(5,2,L1,"pill","Uống trà ngay sau bữa ăn có thể làm giảm hấp thu sắt",
 "Ăn xong uống ngay ly trà đặc – thói quen có thể làm cơ thể hấp thu ít sắt hơn?",
 ["Hay mệt, da xanh, chóng mặt","Thói quen trà đặc ngay sau cơm","Đang uống viên sắt nhưng uống cùng trà, cà phê"],
 "uống trà, cà phê ngay trong hoặc sau bữa ăn giàu sắt.",
 ["Theo NIH ODS, polyphenol trong trà, cà phê và canxi có thể làm giảm hấp thu sắt không phải từ thịt (sắt non-heme từ rau, đậu).",
  "Ngược lại, vitamin C (rau quả tươi) giúp tăng hấp thu sắt non-heme khi ăn cùng bữa."],
 ["Uống trà, cà phê cách bữa ăn khoảng 1–2 giờ","Ăn kèm rau quả giàu vitamin C trong bữa có rau, đậu","Viên sắt (nếu được kê): không uống cùng trà, sữa"],
 "phụ nữ hay mệt, kinh nguyệt nhiều nên hỏi bác sĩ xét nghiệm sắt trước khi tự bổ sung.",
 "Trà, cà phê làm giảm hấp thu sắt; vitamin C giúp tăng hấp thu.",
 f"{ODS} – Iron","#HapThuSat")

a(6,1,L1,"water","Uống quá nhiều nước cũng có thể nguy hiểm",
 "\"Uống càng nhiều nước càng tốt\" – không phải lúc nào cũng đúng.",
 ["Ép uống 4–5 lít mỗi ngày để \"thải độc\"","Uống liên tục trong thời gian ngắn","Buồn nôn, đau đầu sau khi uống rất nhiều nước"],
 "tin rằng uống thật nhiều nước giúp đẹp da, giảm cân, thải độc.",
 ["Uống quá nhiều nước trong thời gian ngắn có thể làm loãng natri trong máu (hạ natri máu), gây buồn nôn, đau đầu, lú lẫn – nặng có thể nguy hiểm.",
  "Thận người khỏe có giới hạn lượng nước xử lý được mỗi giờ. Uống đủ theo nhu cầu, không cần ép quá mức."],
 ["Uống đủ theo nhu cầu, rải đều trong ngày","Khi vận động lâu ra nhiều mồ hôi: bù cả nước và điện giải","Không thi uống nước, không ép uống lượng lớn một lúc"],
 "đủ là tốt – người bệnh tim, thận, gan cần lượng nước theo chỉ định bác sĩ.",
 "Uống quá nhiều nước trong thời gian ngắn có thể gây hạ natri máu.",
 "NHS – Hyponatraemia; tài liệu sinh lý thận","#UongNuocVuaDu")

a(6,2,L1,"flask","Nước kiềm \"chữa bệnh\" – điều quảng cáo không nói",
 "Nước kiềm có thật sự thay đổi được độ pH của máu bạn?",
 ["Nghe quảng cáo nước kiềm \"trung hòa axit\"","Mua máy, mua nước giá cao","Kỳ vọng cải thiện bệnh mạn tính"],
 "tin vào lời quảng cáo \"kiềm hóa cơ thể\".",
 ["Cơ thể giữ pH máu ổn định trong khoảng hẹp (khoảng 7,35–7,45) nhờ phổi và thận, bất kể bạn ăn uống gì.",
  "Nước kiềm vào dạ dày sẽ gặp axit dạ dày. Hiện chưa có bằng chứng vững chắc rằng nước kiềm phòng hay chữa bệnh."],
 ["Ưu tiên nước sạch, an toàn – đó mới là điều quan trọng nhất","Hỏi: lời quảng cáo dựa trên nghiên cứu nào?","Không bỏ điều trị để thay bằng loại nước đặc biệt"],
 "chọn nước uống an toàn và đủ lượng; lời hứa \"chữa bệnh\" từ nước uống cần được kiểm chứng.",
 "pH máu được phổi và thận giữ ổn định – không phụ thuộc loại nước bạn uống.",
 "Tài liệu sinh lý học về cân bằng axit–bazơ; Mayo Clinic – Alkaline water","#NuocKiem")

a(7,1,L1,"water","Nước cho trẻ nhỏ và người lớn tuổi: hai nhóm dễ thiếu nước nhất",
 "Con nhỏ mải chơi, ông bà ít khát – ai nhắc họ uống nước?",
 ["Trẻ đi học về môi khô, nước tiểu sẫm","Ông bà sợ đi tiểu đêm nên ít uống","Mùa nóng, sốt, tiêu chảy"],
 "chờ trẻ và người già tự đòi uống.",
 ["Trẻ nhỏ có tỷ lệ nước cơ thể cao và dễ mất nước khi sốt, tiêu chảy, nắng nóng. Người cao tuổi giảm cảm giác khát.",
  "Khi tiêu chảy, nôn, nên bù nước và điện giải theo hướng dẫn nhân viên y tế (ví dụ dung dịch bù nước ORS)."],
 ["Để bình nước riêng cho trẻ, nhắc uống vào giờ ra chơi","Mời ông bà uống nước theo giờ, nhiều vào buổi sáng – chiều","Theo dõi dấu hiệu: môi khô, tiểu ít, lừ đừ"],
 "trẻ hoặc người già có dấu hiệu mất nước kèm lừ đừ, tiểu rất ít cần đưa đi khám ngay.",
 "Trẻ nhỏ và người cao tuổi là hai nhóm dễ thiếu nước nhất.",
 "WHO – Oral rehydration salts; NHS – Dehydration","#NuocChoGiaDinh")

a(7,2,LR,"water","Nhìn lại tuần 1: uống nước – thói quen nhỏ, tác động lớn",
 "Tuần này bạn đã đổi được thói quen uống nước nào?",None,None,None,None,
 "đặt bình nước trong tầm mắt và rửa nó mỗi tối.",
 "Uống đều trong ngày, nước sạch, bình sạch – nền móng của dinh dưỡng.",
 "Tổng hợp các bài ngày 1–7","#NhinLaiTuan1",
 R=["Phụ nữ cần khoảng 2 lít nước/ngày, tính cả nước trong thức ăn","Nước tiểu vàng nhạt là dấu hiệu đủ nước","Đun sôi sùng sục 1 phút – không loại bỏ hóa chất","Thay lõi lọc đúng hạn","Uống rải đều, đừng đợi khát","Đồ uống ngọt, nước ép tính là đường tự do","Caffeine khoảng 400 mg/ngày là giới hạn thường gặp","Trà cách bữa ăn 1–2 giờ","Uống quá nhiều cũng có hại"])

# ===== TUẦN 2: HẤP THU & LIỀU DÙNG =====
a(8,1,L2,"pill","Vitamin tan trong dầu (A, D, E, K): uống lúc đói có thể phí",
 "Uống vitamin D lúc bụng đói buổi sáng – cơ thể hấp thu được bao nhiêu?",
 ["Uống viên vitamin ngay khi thức dậy","Ăn sáng rất ít chất béo","Không biết vitamin nào tan trong dầu"],
 "uống mọi loại vitamin cùng lúc, lúc nào nhớ thì uống.",
 ["Vitamin A, D, E, K tan trong chất béo. NIH ODS ghi nhận có chất béo trong bữa ăn giúp tăng hấp thu vitamin D.",
  "Vì tan trong dầu, các vitamin này được tích trữ trong cơ thể – dùng quá liều kéo dài có thể tích lũy gây hại."],
 ["Uống vitamin tan trong dầu cùng bữa ăn chính có chút dầu mỡ, trứng, cá","Không tự tăng liều vì nghĩ \"uống nhiều cho nhanh đủ\"","Ghi lại tất cả viên đang uống để tránh trùng lặp"],
 "chỉ bổ sung khi có nhu cầu thực sự, theo tư vấn của bác sĩ, dược sĩ.",
 "Vitamin A, D, E, K hấp thu tốt hơn khi có chất béo trong bữa ăn.",
 f"{ODS} – Vitamin D","#VitaminTanTrongDau")

a(8,2,L2,"pill","Vitamin tan trong nước \"dư thì thải ra\" – đúng, nhưng chưa đủ",
 "Vitamin C, B uống dư thì đi ra nước tiểu – vậy uống bao nhiêu cũng được?",
 ["Uống vitamin C liều 1.000–2.000 mg mỗi ngày","Uống nhiều loại viên đều có vitamin B6","Tê bì tay chân không rõ lý do"],
 "nghĩ vitamin tan trong nước thì không bao giờ quá liều.",
 ["Vitamin tan trong nước vẫn có mức tối đa (UL). Theo NIH ODS, UL của vitamin C ở người lớn là 2.000 mg/ngày; vượt mức có thể gây tiêu chảy, buồn nôn.",
  "Vitamin B6 có UL 100 mg/ngày; dùng liều cao kéo dài có liên quan đến tổn thương thần kinh, gây tê bì."],
 ["Cộng tổng lượng từ tất cả các viên đang dùng","Đọc nhãn: so với mức nhu cầu khuyến nghị, không chọn \"càng cao càng tốt\"","Ưu tiên rau quả tươi để nhận vitamin C"],
 "bổ sung theo nhu cầu; tê bì kéo dài khi đang uống vitamin B liều cao cần báo bác sĩ.",
 "Vitamin C có mức tối đa 2.000 mg/ngày; B6 là 100 mg/ngày (người lớn).",
 f"{ODS} – Vitamin C; Vitamin B6","#VitaminTanTrongNuoc")

a(9,1,L2,"bowl","Sắt từ rau và sắt từ thịt: cơ thể hấp thu khác nhau",
 "Ăn rau dền, rau muống nhiều mà vẫn thiếu sắt – vì sao?",
 ["Ăn chay hoặc ít ăn thịt đỏ","Kinh nguyệt nhiều, hay mệt","Chỉ ăn rau mà không có món chua, trái cây"],
 "ăn nhiều rau xanh và nghĩ vậy là đủ sắt.",
 ["Sắt heme (từ thịt, cá, gia cầm) hấp thu tốt hơn sắt non-heme (từ rau, đậu, ngũ cốc), theo NIH ODS.",
  "Ăn kèm thực phẩm giàu vitamin C và một ít thịt, cá trong bữa giúp cơ thể hấp thu sắt non-heme tốt hơn."],
 ["Thêm cam, ổi, cà chua, rau sống vào bữa có rau đậu","Người ăn chay: kết hợp đậu, hạt với rau quả tươi","Phụ nữ hay mệt: hỏi bác sĩ xét nghiệm công thức máu, ferritin"],
 "kết hợp thực phẩm thông minh; không tự uống viên sắt khi chưa xét nghiệm – sắt dư cũng gây hại.",
 "Sắt từ thịt hấp thu tốt hơn; vitamin C giúp tăng hấp thu sắt từ rau.",
 f"{ODS} – Iron","#SatHemeNonHeme")

a(9,2,L2,"bone","Canxi: uống một lần 1.000 mg không bằng chia hai lần",
 "Uống một viên canxi thật to cho xong – cơ thể có hấp thu hết không?",
 ["Uống canxi liều cao một lần","Đầy bụng, táo bón khi uống canxi","Không biết loại carbonate hay citrate"],
 "uống tất cả canxi vào một lúc cho tiện.",
 ["NIH ODS cho biết canxi được hấp thu tốt nhất khi dùng từ 500 mg trở xuống mỗi lần; nếu cần 1.000 mg từ viên uống, nên chia 2 lần.",
  "Canxi carbonate hấp thu tốt khi uống cùng bữa ăn; canxi citrate hấp thu được cả lúc đói hoặc no."],
 ["Ưu tiên canxi từ thực phẩm: sữa, sữa chua, đậu phụ, cá nhỏ ăn cả xương, rau xanh","Nếu được khuyên bổ sung: chia ≤500 mg mỗi lần","Canxi carbonate: uống trong bữa ăn"],
 "tổng canxi (ăn + uống) không vượt mức tối đa: 2.500 mg/ngày (19–50 tuổi), 2.000 mg/ngày (từ 51 tuổi).",
 "Canxi hấp thu tốt nhất khi mỗi lần từ 500 mg trở xuống.",
 f"{ODS} – Calcium","#HapThuCanxi")

a(10,1,L2,"clock","Canxi và sắt – hai viên không nên uống cùng lúc",
 "Bạn có đang uống viên sắt và viên canxi cùng một lúc buổi sáng?",
 ["Uống tất cả viên bổ sung một lần","Đang dùng sắt theo chỉ định nhưng vẫn thiếu","Uống sắt với sữa"],
 "gom tất cả viên vào một lần uống cho dễ nhớ.",
 ["Canxi có thể làm giảm hấp thu sắt khi dùng cùng lúc – NIH ODS ghi nhận tương tác này.",
  "Một số viên tổng hợp đã có cả hai; với viên riêng lẻ, dùng cách nhau vài giờ giúp tận dụng tốt hơn."],
 ["Sắt: uống lúc dạ dày tương đối trống hoặc theo hướng dẫn, kèm vitamin C","Canxi: uống vào bữa khác, cách sắt vài giờ","Hỏi dược sĩ lịch uống khi dùng nhiều loại"],
 "xin dược sĩ lập lịch uống khi dùng từ 2 loại thực phẩm bổ sung trở lên.",
 "Canxi có thể làm giảm hấp thu sắt – nên uống cách nhau.",
 f"{ODS} – Iron; Calcium","#LichUongVitamin")

a(10,2,L2,"sun","Vitamin D: 1 mcg = 40 IU, và mức tối đa là 4.000 IU/ngày",
 "Viên vitamin D 10.000 IU uống mỗi ngày – có ổn không?",
 ["Uống vitamin D liều cao mà chưa xét nghiệm","Không phân biệt IU và mcg","Dùng nhiều sản phẩm đều có vitamin D"],
 "chọn viên có số IU lớn nhất vì nghĩ \"càng cao càng tốt\".",
 ["Theo NIH ODS: 1 mcg vitamin D = 40 IU. Nhu cầu khuyến nghị người lớn dưới 70 tuổi là 15 mcg (600 IU)/ngày; mức tối đa (UL) là 100 mcg (4.000 IU)/ngày.",
  "Nồng độ 25(OH)D từ 50 nmol/L (20 ng/mL) được xem là đủ với đa số người; trên 125 nmol/L (50 ng/mL) có thể liên quan tác dụng bất lợi."],
 ["Ra nắng hợp lý, ăn cá béo, trứng","Xét nghiệm 25(OH)D nếu bác sĩ thấy cần trước khi bổ sung liều cao","Cộng vitamin D từ tất cả sản phẩm đang dùng"],
 "liều trên 4.000 IU/ngày chỉ dùng khi có chỉ định và theo dõi của bác sĩ.",
 "Vitamin D: 1 mcg = 40 IU; mức tối đa người lớn 4.000 IU/ngày.",
 f"{ODS} – Vitamin D","#VitaminDDungLieu")

a(11,1,L2,"scale","\"Càng nhiều càng tốt\" – điều sai lầm nhất về vi chất",
 "Bạn có biết mỗi vitamin, khoáng chất đều có một \"mức trần\" an toàn?",
 ["Uống 3–4 loại viên tổng hợp cùng lúc","Thấy liều cao trên nhãn là yên tâm","Không biết UL là gì"],
 "chọn sản phẩm có hàm lượng cao nhất để \"bù\" chế độ ăn.",
 ["Các cơ quan dinh dưỡng đặt ra Mức tiêu thụ tối đa chấp nhận được (UL) – lượng hằng ngày tối đa mà gần như không gây hại. UL không phải mức khuyến nghị.",
  "Ví dụ theo NIH ODS ở người lớn: sắt 45 mg, kẽm 40 mg, vitamin A dạng có sẵn 3.000 mcg RAE mỗi ngày."],
 ["Liệt kê tất cả viên đang uống và cộng tổng từng chất","So với nhu cầu khuyến nghị, không phải với mức tối đa","Ăn đa dạng trước, bổ sung khi thật sự thiếu"],
 "đủ là tốt nhất – vượt UL kéo dài có thể gây hại cho gan, thận, thần kinh.",
 "Mỗi vi chất có mức tối đa (UL) – vượt qua kéo dài có thể gây hại.",
 f"{ODS} – Dietary Reference Intakes","#MucTranViChat")

a(11,2,L2,"liver","Vitamin A liều cao: hại gan và nguy hiểm khi mang thai",
 "Viên dầu gan cá, viên đẹp da, viên sáng mắt – bạn đang nạp bao nhiêu vitamin A?",
 ["Uống dầu gan cá kèm viên tổng hợp","Đang chuẩn bị mang thai","Dùng thêm sản phẩm đẹp da có vitamin A"],
 "dùng nhiều sản phẩm cùng chứa vitamin A mà không cộng tổng.",
 ["Theo NIH ODS, vitamin A dạng có sẵn (retinol) dùng quá nhiều có thể gây tổn thương gan, đau đầu, và dị tật thai nhi; UL người lớn là 3.000 mcg RAE/ngày.",
  "Beta-carotene từ rau củ màu cam, xanh đậm không gây ngộ độc vitamin A như retinol."],
 ["Ưu tiên vitamin A từ rau củ: cà rốt, bí đỏ, rau xanh đậm","Kiểm tra vitamin A trên nhãn tất cả sản phẩm","Phụ nữ mang thai, chuẩn bị mang thai: hỏi bác sĩ trước khi dùng"],
 "phụ nữ mang thai không tự dùng vitamin A liều cao.",
 "Vitamin A dạng retinol quá liều có thể hại gan và thai nhi.",
 f"{ODS} – Vitamin A","#VitaminAQuaLieu")

a(12,1,L2,"liver","Thảo dược \"tự nhiên\" và gan: chiết xuất trà xanh, nghệ liều cao",
 "\"Tự nhiên nên an toàn\" – gan của bạn có đồng ý không?",
 ["Uống viên chiết xuất trà xanh để giảm cân","Uống viên nghệ liều cao dài ngày","Mệt mỏi, vàng da không rõ lý do"],
 "tin rằng mọi sản phẩm từ thảo dược đều vô hại.",
 ["Cơ sở dữ liệu LiverTox của NIH ghi nhận các ca tổn thương gan liên quan đến chiết xuất trà xanh đậm đặc và một số sản phẩm nghệ/curcumin liều cao.",
  "Uống trà xanh, dùng nghệ trong nấu ăn khác với viên chiết xuất cô đặc nhiều lần."],
 ["Dùng thảo dược ở dạng thực phẩm quen thuộc","Báo bác sĩ mọi thực phẩm bổ sung đang dùng","Ngưng và đi khám nếu vàng da, nước tiểu sẫm, mệt bất thường"],
 "\"tự nhiên\" không đồng nghĩa với an toàn ở mọi liều – hỏi chuyên gia trước khi dùng dài ngày.",
 "Chiết xuất thảo dược cô đặc có thể gây tổn thương gan ở một số người.",
 "NIH LiverTox – Green Tea; Turmeric","#ThaoDuocVaGan")

a(12,2,L2,"kidney","Thận và thực phẩm bổ sung: khi nào nên thận trọng",
 "Thận lọc mỗi ngày – bạn có đang giao thêm việc nặng cho thận?",
 ["Uống bột protein liều cao mà ít uống nước","Vitamin C liều rất cao dài ngày","Đã có bệnh thận nhưng tự dùng thực phẩm bổ sung"],
 "dùng sản phẩm bổ sung mà không nghĩ đến thận.",
 ["NIH ODS ghi nhận vitamin C liều cao có thể làm tăng nguy cơ sỏi thận ở một số người, nhất là người có tiền sử sỏi.",
  "Người bệnh thận mạn thường cần kiểm soát đạm, kali, phốt pho; nhiều thực phẩm bổ sung không phù hợp."],
 ["Uống đủ nước mỗi ngày","Không tự dùng protein, vitamin liều cao kéo dài","Người có bệnh thận: hỏi bác sĩ trước mọi sản phẩm"],
 "người có bệnh thận, tiền sử sỏi thận cần hỏi bác sĩ trước khi dùng bất kỳ thực phẩm bổ sung nào.",
 "Vitamin C liều cao có thể tăng nguy cơ sỏi thận ở người có tiền sử.",
 f"{ODS} – Vitamin C; Viện Quốc gia về Đái tháo đường, Tiêu hóa và Bệnh thận Hoa Kỳ (NIDDK)","#ThanVaBoSung")

a(13,1,L2,"eye","Đọc nhãn viên uống: \"hàm lượng\" và \"% nhu cầu\" nói gì?",
 "Mặt sau hộp viên uống toàn số – nhìn con số nào trước?",
 ["Chỉ đọc lời quảng cáo mặt trước","Không biết % là so với cái gì","Không xem khối lượng nguyên tố"],
 "chọn theo bao bì đẹp, lời hứa hấp dẫn.",
 ["Bảng thành phần ghi hàm lượng mỗi chất trong một lần dùng và thường kèm % so với nhu cầu khuyến nghị hằng ngày.",
  "Với khoáng chất, cần nhìn lượng nguyên tố (ví dụ canxi nguyên tố), không phải khối lượng hợp chất (như canxi carbonate)."],
 ["Xem \"liều dùng mỗi lần\" và hàm lượng tương ứng","Chất nào vượt nhiều lần nhu cầu: cân nhắc kỹ","Ở Việt Nam, sản phẩm phải ghi \"Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh\""],
 "đọc phần thành phần trước lời quảng cáo; mang hộp đến hỏi dược sĩ nếu chưa rõ.",
 "Đọc hàm lượng nguyên tố và % nhu cầu – không phải lời quảng cáo.",
 f"{ODS} – Dietary Supplements: What You Need to Know; quy định ghi nhãn thực phẩm bảo vệ sức khỏe tại Việt Nam","#DocNhanVienUong")

a(13,2,L2,"shield","Thực phẩm bổ sung và thuốc: những cặp tương tác cần biết",
 "Bạn có kể với bác sĩ về các viên bổ sung đang uống không?",
 ["Đang dùng thuốc chống đông, thuốc huyết áp","Tự uống thêm thảo dược, vitamin","Không nghĩ thực phẩm bổ sung có thể ảnh hưởng thuốc"],
 "không báo bác sĩ vì nghĩ \"chỉ là thực phẩm\".",
 ["NIH ODS cảnh báo một số thực phẩm bổ sung có thể tương tác với thuốc: vitamin K ảnh hưởng thuốc chống đông warfarin; cỏ St. John làm giảm hiệu quả nhiều loại thuốc.",
  "Canxi, sắt có thể làm giảm hấp thu một số kháng sinh và thuốc tuyến giáp nếu uống cùng lúc."],
 ["Viết danh sách tất cả thuốc và thực phẩm bổ sung","Mang danh sách mỗi lần đi khám","Hỏi dược sĩ khoảng cách giữa các loại"],
 "luôn báo bác sĩ, dược sĩ mọi sản phẩm đang dùng, kể cả thảo dược.",
 "Vitamin K, cỏ St. John, canxi, sắt có thể tương tác với thuốc.",
 f"{ODS} – Dietary Supplements: What You Need to Know","#TuongTacThuoc")

a(14,1,L2,"muscle","Đạm (protein) mỗi ngày bao nhiêu? Chia đều quan trọng hơn dồn một bữa",
 "Sáng bánh mì, trưa cơm qua loa, tối ăn thật nhiều thịt – cơ thể dùng được bao nhiêu đạm?",
 ["Bữa sáng gần như không có đạm","Dồn đạm vào bữa tối","Tuổi 40 thấy cơ nhão, yếu dần"],
 "ăn đạm nhiều vào một bữa, hoặc uống bột protein thay bữa.",
 ["Nhu cầu khuyến nghị (RDA) cho người lớn khỏe mạnh là khoảng 0,8 g đạm/kg cân nặng/ngày – người 55 kg cần khoảng 44 g.",
  "Một số chuyên gia lão khoa khuyến nghị người cao tuổi khoảng 1,0–1,2 g/kg/ngày để giữ khối cơ; chia đều các bữa giúp cơ thể sử dụng tốt hơn."],
 ["Mỗi bữa có một nguồn đạm: trứng, cá, thịt, đậu phụ, sữa","Bữa sáng thêm trứng hoặc sữa","Kết hợp vận động để giữ cơ"],
 "người có bệnh thận cần hỏi bác sĩ về lượng đạm phù hợp.",
 "Người lớn cần khoảng 0,8 g đạm/kg/ngày – chia đều các bữa.",
 "Institute of Medicine – DRI for macronutrients; Bauer và cộng sự, nhóm PROT-AGE (2013)","#DamMoiNgay")

a(14,2,LR,"pill","Nhìn lại tuần 2: hấp thu đúng quan trọng hơn uống nhiều",
 "Tuần này bạn đã \"dọn\" lại tủ thuốc bổ chưa?",None,None,None,None,
 "liệt kê mọi viên đang uống, cộng tổng từng chất, rồi mang hỏi dược sĩ.",
 "Hấp thu đúng cách và đúng liều quan trọng hơn uống nhiều.",
 "Tổng hợp các bài ngày 8–14","#NhinLaiTuan2",
 R=["Vitamin A, D, E, K uống cùng bữa có chất béo","Vitamin tan trong nước vẫn có mức tối đa","Vitamin C giúp hấp thu sắt từ rau","Canxi ≤500 mg mỗi lần, uống cách sắt","Vitamin D: mức tối đa 4.000 IU/ngày","Mỗi vi chất có mức trần (UL)","Chiết xuất thảo dược cô đặc có thể hại gan","Báo bác sĩ mọi sản phẩm đang dùng","Đạm 0,8 g/kg/ngày, chia đều bữa"])

# ===== TUẦN 3: DINH DƯỠNG CƠ QUAN =====
a(15,1,L3,"brain","Chế độ ăn MIND – thực đơn được nghiên cứu cho trí nhớ",
 "Hay quên chìa khóa, quên việc – bữa ăn có liên quan đến trí nhớ không?",
 ["Bố mẹ bắt đầu hay quên","Ăn nhiều đồ chiên, đồ ngọt","Ít rau lá xanh, ít cá"],
 "tìm viên uống bổ não thay vì nhìn lại bữa ăn.",
 ["Chế độ ăn MIND (Morris và cộng sự, 2015) kết hợp Địa Trung Hải và DASH: nhiều rau lá xanh, các loại hạt, quả mọng, đậu, ngũ cốc nguyên hạt, cá, dầu oliu; hạn chế đồ chiên, đồ ngọt, bơ.",
  "Nghiên cứu quan sát ghi nhận người theo MIND sát hơn có nguy cơ Alzheimer thấp hơn. Đây là liên quan, chưa phải bằng chứng nhân quả chắc chắn."],
 ["Mỗi ngày một đĩa rau lá xanh","Một nắm nhỏ hạt (đậu phộng, hạt điều) vài lần/tuần","Cá ít nhất 1 lần/tuần, giảm đồ chiên"],
 "bữa ăn cân bằng kèm vận động, ngủ đủ, kết nối xã hội là cách bảo vệ trí nhớ được khuyến nghị.",
 "Rau lá xanh, hạt, cá, đậu – nền tảng của chế độ ăn MIND cho trí nhớ.",
 "Morris và cộng sự, Alzheimer's & Dementia (2015)","#AnChoTriNho")

a(15,2,L3,"heart","Omega-3 từ cá: 2 bữa cá mỗi tuần",
 "Viên dầu cá hay bữa cá kho – cái nào được khuyến nghị nhiều hơn?",
 ["Ít ăn cá, nhiều thịt đỏ","Uống viên dầu cá mà không rõ liều","Nghĩ cá nước ngọt không có omega-3"],
 "uống viên dầu cá thay cho việc ăn cá.",
 ["Hiệp hội Tim mạch Hoa Kỳ (AHA) khuyến nghị ăn cá, nhất là cá béo, khoảng 2 lần/tuần.",
  "Cá béo như cá thu, cá hồi, cá trích, cá mòi giàu omega-3 EPA và DHA. Ăn cá còn nhận được đạm, vitamin D, selen."],
 ["Lên thực đơn 2 bữa cá/tuần: cá thu, cá nục, cá mòi","Hấp, kho, nướng thay vì chiên ngập dầu","Người dị ứng cá, ăn chay: hỏi chuyên gia về nguồn thay thế"],
 "ưu tiên ăn cá; viên dầu cá liều cao chỉ dùng khi có chỉ định.",
 "AHA khuyến nghị ăn cá khoảng 2 lần mỗi tuần.",
 "American Heart Association – Fish and Omega-3 Fatty Acids","#OmegaTuCa")

a(16,1,L3,"joint","Giảm 1 kg cân nặng – đầu gối nhẹ đi khoảng 4 kg lực mỗi bước",
 "Đau gối khi leo cầu thang – cân nặng có liên quan không?",
 ["Đau gối, cứng khớp buổi sáng","Tăng cân dần sau tuổi 35","Ngại vận động vì đau"],
 "tìm thuốc bôi, viên uống bổ khớp mà chưa nghĩ đến cân nặng.",
 ["Nghiên cứu của Messier và cộng sự (2005) trên người thừa cân bị thoái hóa khớp gối: mỗi 1 đơn vị cân nặng giảm đi tương ứng khoảng 4 đơn vị lực tác động lên gối mỗi bước đi.",
  "Giảm cân vừa phải kết hợp tập luyện được nhiều hướng dẫn điều trị thoái hóa khớp gối khuyến nghị."],
 ["Giảm cân từ từ, khoảng 0,5 kg/tuần","Đi bộ, đạp xe, bơi – nhẹ cho khớp","Tập cơ đùi để đỡ cho khớp gối"],
 "đau khớp kèm sưng nóng đỏ hoặc đau tăng dần cần đi khám xương khớp.",
 "Giảm 1 kg cân nặng giúp giảm khoảng 4 kg lực lên gối mỗi bước.",
 "Messier và cộng sự, Arthritis & Rheumatism (2005)","#CanNangVaKhop")

a(16,2,L3,"bone","Glucosamine cho khớp – nghiên cứu lớn nói gì?",
 "Viên bổ khớp uống mấy năm – bằng chứng khoa học đứng ở đâu?",
 ["Uống glucosamine nhiều năm","Không thấy đỡ nhưng sợ ngưng","Bỏ qua tập luyện"],
 "trông chờ hoàn toàn vào viên bổ khớp.",
 ["Thử nghiệm GAIT (Clegg và cộng sự, NEJM 2006) trên khoảng 1.500 người thoái hóa khớp gối: nhìn chung glucosamine, chondroitin không giảm đau rõ rệt hơn giả dược.",
  "Kết quả các nghiên cứu còn trái chiều; tập luyện và kiểm soát cân nặng có bằng chứng nhất quán hơn."],
 ["Ưu tiên tập luyện đều đặn phù hợp","Giữ cân nặng hợp lý","Hỏi bác sĩ trước khi dùng dài ngày, đặc biệt khi dùng thuốc chống đông"],
 "nền tảng điều trị thoái hóa khớp là vận động, kiểm soát cân nặng và theo dõi của bác sĩ.",
 "Thử nghiệm GAIT: glucosamine nhìn chung không vượt trội giả dược.",
 "Clegg và cộng sự, New England Journal of Medicine (2006)","#BoKhop")

a(17,1,L3,"gut","25 g chất xơ mỗi ngày – bạn đang ăn được bao nhiêu?",
 "Táo bón, đầy hơi – bạn có đang \"bỏ đói\" vi khuẩn có lợi trong ruột?",
 ["Ăn cơm trắng, bánh mì trắng là chính","Rất ít rau, đậu, trái cây","Táo bón kéo dài"],
 "uống thuốc nhuận tràng mà không đổi bữa ăn.",
 ["EFSA cho rằng 25 g chất xơ/ngày là đủ cho chức năng ruột bình thường ở người lớn.",
  "Chất xơ là \"thức ăn\" cho vi khuẩn có lợi trong ruột, giúp phân mềm và đi tiêu đều."],
 ["Đổi một phần cơm trắng sang gạo lứt, khoai, bắp","Mỗi bữa nửa đĩa rau","Thêm đậu các loại 3–4 lần/tuần, tăng dần và uống đủ nước"],
 "tăng chất xơ từ từ để ruột thích nghi; thay đổi thói quen đi tiêu kéo dài hoặc có máu cần đi khám.",
 "EFSA: 25 g chất xơ/ngày đủ cho chức năng ruột bình thường.",
 "EFSA – Dietary reference values for carbohydrates and dietary fibre (2010)","#ChatXo")

a(17,2,L3,"gut","Thực phẩm lên men và đa dạng vi khuẩn ruột: nghiên cứu Stanford 2021",
 "Dưa chua, sữa chua, kim chi – có tác dụng gì với đường ruột?",
 ["Bụng hay khó chịu","Ăn ít thực phẩm lên men","Chỉ nghĩ đến men vi sinh dạng viên"],
 "mua viên men vi sinh thay vì để ý thực phẩm hằng ngày.",
 ["Nghiên cứu của Wastyk và cộng sự (Cell, 2021): nhóm ăn nhiều thực phẩm lên men trong 10 tuần tăng đa dạng vi khuẩn ruột và giảm một số chỉ dấu viêm.",
  "Nghiên cứu còn nhỏ (36 người). Thực phẩm lên men muối như dưa cà có nhiều muối – cần ăn vừa phải."],
 ["Thêm sữa chua không đường vào bữa phụ","Dưa chua, kim chi: ăn lượng nhỏ vì nhiều muối","Kết hợp nhiều rau để \"nuôi\" vi khuẩn có lợi"],
 "đa dạng thực phẩm lên men và chất xơ là hướng tiếp cận an toàn cho đường ruột.",
 "Ăn thực phẩm lên men 10 tuần tăng đa dạng vi khuẩn ruột (Stanford, 2021).",
 "Wastyk và cộng sự, Cell (2021)","#ThucPhamLenMen")

a(18,1,L3,"liver","Gan nhiễm mỡ không chỉ do rượu bia",
 "Không uống rượu mà vẫn bị gan nhiễm mỡ – vì sao?",
 ["Khám sức khỏe phát hiện gan nhiễm mỡ","Vòng bụng to dần","Ít vận động, ăn nhiều tinh bột, đồ ngọt"],
 "mua thuốc bổ gan, trà mát gan uống mà không đổi lối sống.",
 ["Bệnh gan nhiễm mỡ liên quan rối loạn chuyển hóa (trước gọi là gan nhiễm mỡ không do rượu) gắn với thừa cân, béo bụng, tiểu đường, mỡ máu cao.",
  "Theo NIDDK, giảm cân dần qua ăn uống và vận động là cách quan trọng nhất để giảm mỡ gan."],
 ["Giảm đồ uống có đường, bánh kẹo, tinh bột tinh chế","Vận động ít nhất 150 phút/tuần","Giảm cân từ từ nếu thừa cân"],
 "theo dõi định kỳ với bác sĩ; không tự dùng thảo dược \"bổ gan\" khi chưa hỏi chuyên gia.",
 "Giảm cân dần qua ăn uống và vận động là cách quan trọng nhất giảm mỡ gan.",
 "NIDDK – Nonalcoholic Fatty Liver Disease & NASH: Treatment","#GanNhiemMo")

a(18,2,L3,"shield","\"Thải độc\" (detox) – cơ thể bạn đã có sẵn hệ thống",
 "Nhịn ăn uống nước ép 3 ngày để \"thải độc\" – cơ thể có thật sự cần?",
 ["Thấy quảng cáo trà detox, nước ép detox","Mệt mỏi sau đợt nhịn ăn","Kỳ vọng giảm cân nhanh"],
 "theo các liệu trình detox ngắn ngày.",
 ["Gan, thận, ruột, phổi và da là hệ thống thải chất thải của cơ thể, hoạt động liên tục.",
  "Trung tâm Quốc gia về Sức khỏe Bổ sung và Tích hợp Hoa Kỳ (NCCIH) cho biết chưa có nghiên cứu thuyết phục ủng hộ các chương trình detox; một số sản phẩm còn gây hại."],
 ["Uống đủ nước, ăn đủ rau, ngủ đủ","Hạn chế rượu bia – gánh nặng lớn cho gan","Đọc kỹ thành phần trà detox: nhiều loại chứa chất nhuận tràng"],
 "hỗ trợ cơ thể tự thải độc bằng lối sống lành mạnh thay vì liệu trình cấp tốc.",
 "NCCIH: chưa có bằng chứng thuyết phục ủng hộ các chương trình detox.",
 "NCCIH – \"Detoxes\" and \"Cleanses\": What You Need To Know","#SuThatVeDetox")

a(19,1,L3,"bone","Phụ nữ trên 50 tuổi cần 1.200 mg canxi mỗi ngày",
 "Sau 40, mật độ xương bắt đầu giảm – bạn đã chuẩn bị gì cho xương?",
 ["Ít uống sữa, ít ăn thực phẩm giàu canxi","Ít vận động chịu lực","Gia đình có người loãng xương"],
 "chỉ nghĩ đến canxi khi đã đau lưng, gãy xương.",
 ["Theo NIH ODS, phụ nữ 19–50 tuổi cần 1.000 mg canxi/ngày; từ 51 tuổi tăng lên 1.200 mg/ngày.",
  "Sau mãn kinh, estrogen giảm khiến xương mất canxi nhanh hơn. Vitamin D, đạm và vận động chịu lực cùng giữ xương chắc."],
 ["Mỗi ngày 2–3 khẩu phần thực phẩm giàu canxi","Đi bộ nhanh, tập kháng lực vài lần/tuần","Hỏi bác sĩ về đo mật độ xương khi bước vào mãn kinh"],
 "ưu tiên canxi từ thực phẩm; bổ sung khi chế độ ăn không đủ, theo tư vấn bác sĩ.",
 "Phụ nữ từ 51 tuổi cần khoảng 1.200 mg canxi/ngày.",
 f"{ODS} – Calcium","#XuongChac")

a(20,1,L3,"bowl","WHO: dưới 5 g muối mỗi ngày – một thìa cà phê",
 "Nước mắm, hạt nêm, nước chấm – bạn ăn bao nhiêu muối mỗi ngày?",
 ["Món nào cũng chấm thêm","Nấu bằng nhiều hạt nêm, bột ngọt","Ăn nhiều đồ chế biến sẵn, mì gói"],
 "chỉ đếm muối hạt mà quên muối trong nước mắm, nước tương, đồ chế biến.",
 ["WHO khuyến nghị người lớn ăn dưới 5 g muối/ngày (khoảng 1 thìa cà phê). Nhiều người ăn gần gấp đôi mức này.",
  "Ăn nhiều muối liên quan đến tăng huyết áp – yếu tố nguy cơ chính của đột quỵ và bệnh tim."],
 ["Pha loãng nước chấm, giảm số lần chấm","Nêm nhạt dần, dùng chanh, tiêu, rau thơm tạo vị","Hạn chế mì gói, xúc xích, đồ hộp"],
 "giảm muối dần để vị giác thích nghi trong vài tuần.",
 "WHO khuyên dưới 5 g muối mỗi ngày – khoảng 1 thìa cà phê.",
 "WHO – Salt reduction fact sheet","#GiamMuoi")

a(19,2,L3,"muscle","Mất cơ âm thầm sau tuổi 40 – ăn và tập thế nào?",
 "Xách đồ nặng thấy yếu hơn trước – cơ bắp có đang giảm dần?",
 ["Ít tập, chủ yếu ngồi","Ăn ít đạm","Cân nặng không đổi nhưng người nhão hơn"],
 "chỉ quan tâm cân nặng mà không quan tâm khối cơ.",
 ["Khối cơ và sức cơ giảm dần theo tuổi; tình trạng suy giảm nặng gọi là sarcopenia, làm tăng nguy cơ té ngã.",
  "Tập kháng lực kết hợp ăn đủ đạm là cách được khuyến nghị để duy trì khối cơ."],
 ["Tập kháng lực 2 buổi/tuần: chống đẩy tường, ngồi xuống đứng lên, dây kháng lực","Mỗi bữa có nguồn đạm","Đi bộ hằng ngày"],
 "WHO khuyến nghị người lớn tập tăng cường cơ ít nhất 2 ngày/tuần.",
 "Tập kháng lực 2 buổi/tuần + đủ đạm giúp giữ khối cơ.",
 "WHO – Guidelines on physical activity and sedentary behaviour (2020)","#GiuKhoiCo")

a(20,2,L3,"eye","Đường ẩn trong thực phẩm: đọc nhãn tìm \"tên khác\" của đường",
 "Sữa chua, ngũ cốc, nước sốt \"healthy\" – có bao nhiêu thìa đường bên trong?",
 ["Mua ngũ cốc ăn sáng cho cả nhà","Nước sốt, tương ớt dùng hằng ngày","Không biết đường có nhiều tên gọi"],
 "chỉ tránh đường trắng mà không đọc nhãn.",
 ["Đường có nhiều tên trên nhãn: sucrose, glucose, fructose, siro bắp, mạch nha, mật ong, nước ép cô đặc.",
  "Bảng dinh dưỡng ghi lượng đường trên mỗi khẩu phần – 4 g đường xấp xỉ 1 thìa cà phê."],
 ["Xem dòng \"đường\" trong bảng dinh dưỡng, chia 4 để ra số thìa","Chọn sữa chua không đường, thêm trái cây tươi","So sánh 2 sản phẩm cùng loại trước khi mua"],
 "giữ tổng đường tự do dưới mức WHO khuyến nghị bằng cách đọc nhãn.",
 "4 g đường ≈ 1 thìa cà phê – chia lượng đường trên nhãn cho 4.",
 "WHO – Guideline: Sugars intake (2015); hướng dẫn đọc nhãn dinh dưỡng","#DuongAn")

a(21,1,L3,"clock","Ăn chậm, nhai kỹ – thói quen bị bỏ quên",
 "Bữa trưa của bạn kéo dài bao lâu – 10 phút hay 20 phút?",
 ["Ăn vội trước màn hình","Ăn xong vẫn thấy chưa no rồi ăn thêm","Đầy bụng, ợ hơi sau ăn"],
 "ăn nhanh để kịp làm việc tiếp.",
 ["Tín hiệu no từ ruột lên não cần thời gian. Một số nghiên cứu ghi nhận ăn chậm giúp ăn ít hơn và thấy no hơn.",
  "Nhai kỹ giúp tiêu hóa dễ hơn và tận hưởng bữa ăn hơn."],
 ["Đặt đũa xuống giữa các miếng","Bữa ăn kéo dài khoảng 20 phút","Tắt điện thoại, tivi khi ăn"],
 "ăn chánh niệm (tập trung vào bữa ăn) là thói quen đơn giản, không tốn chi phí.",
 "Ăn chậm, khoảng 20 phút một bữa, giúp nhận tín hiệu no.",
 "Tài liệu về sinh lý no và ăn chánh niệm","#AnCham")

a(21,2,LR,"heart","Nhìn lại tuần 3: mỗi cơ quan đều \"ăn\" theo cách riêng",
 "Bạn đã thêm rau, cá, đậu vào thực đơn tuần này chưa?",None,None,None,None,
 "chọn 1 thay đổi: thêm 2 bữa cá/tuần, hoặc nửa đĩa rau mỗi bữa.",
 "Não, khớp, ruột, gan, xương đều cần cùng một nền tảng: bữa ăn đa dạng và vận động.",
 "Tổng hợp các bài ngày 15–21","#NhinLaiTuan3",
 R=["MIND: rau lá xanh, hạt, cá, đậu cho trí nhớ","Cá khoảng 2 lần/tuần","Giảm cân giúp giảm tải cho đầu gối","Viên bổ khớp: bằng chứng còn trái chiều","Chất xơ 25 g/ngày","Thực phẩm lên men và đa dạng vi khuẩn ruột","Gan nhiễm mỡ: giảm cân dần, vận động","Detox: cơ thể đã có hệ thống riêng","Canxi + vận động chịu lực + tập kháng lực","Muối dưới 5 g/ngày, đọc nhãn tìm đường ẩn"])

# ===== TUẦN 4: TÂM TRÍ & TỈNH TÁO TRƯỚC QUẢNG CÁO =====
a(22,1,L4,"brain","Ăn uống và tâm trạng: thử nghiệm SMILES 2017",
 "Bữa ăn có liên quan đến tinh thần của bạn không?",
 ["Căng thẳng, buồn bã kéo dài","Ăn uống thất thường, nhiều đồ chế biến sẵn","Bỏ bữa khi bận"],
 "tìm cách \"giải tỏa\" bằng đồ ngọt, đồ chiên.",
 ["Thử nghiệm SMILES (Jacka và cộng sự, BMC Medicine 2017): người bị trầm cảm được hỗ trợ cải thiện chế độ ăn theo kiểu Địa Trung Hải trong 12 tuần có cải thiện triệu chứng nhiều hơn nhóm chỉ được hỗ trợ xã hội.",
  "Nghiên cứu nhỏ (67 người) và người tham gia vẫn điều trị thông thường. Chế độ ăn là hỗ trợ, không thay thế điều trị."],
 ["Ăn đủ bữa, đủ rau, đậu, cá, hạt","Giảm đồ ngọt, đồ chế biến sẵn","Kết hợp vận động, ngủ đủ, trò chuyện với người thân"],
 "buồn bã, mất hứng thú kéo dài trên 2 tuần nên gặp bác sĩ hoặc chuyên gia tâm lý.",
 "Cải thiện chế độ ăn hỗ trợ cải thiện triệu chứng trầm cảm (SMILES, 2017).",
 "Jacka và cộng sự, BMC Medicine (2017)","#AnUongVaTamTrang")

a(22,2,L4,"heart","Ăn theo cảm xúc: khi cái miệng đói thay cho trái tim mệt",
 "Mở tủ lạnh lúc 10 giờ tối – bạn đói thật hay đang mệt, buồn, chán?",
 ["Ăn vặt khi căng thẳng","Ăn xong lại thấy có lỗi","Thèm đồ ngọt, đồ giòn vào buổi tối"],
 "tự trách bản thân hoặc ăn kiêng khắt khe hơn.",
 ["Ăn theo cảm xúc là phản ứng phổ biến: dùng đồ ăn để xoa dịu căng thẳng, buồn chán, mệt mỏi.",
  "Nhận diện cảm xúc trước khi ăn giúp phân biệt cơn đói thật (đến từ từ, ăn gì cũng được) và cơn thèm cảm xúc (đến đột ngột, thèm món cụ thể)."],
 ["Trước khi ăn vặt, dừng 1 phút hỏi: mình đang cảm thấy gì?","Có sẵn lựa chọn thay thế: đi bộ, gọi điện, tắm nước ấm","Ăn đủ 3 bữa để tránh đói cồn cào buổi tối"],
 "đối xử nhẹ nhàng với bản thân; nếu ăn uống mất kiểm soát thường xuyên, hãy tìm chuyên gia hỗ trợ.",
 "Cơn đói thật đến từ từ; cơn thèm cảm xúc đến đột ngột.",
 "Tài liệu tâm lý học dinh dưỡng về ăn theo cảm xúc","#AnTheoCamXuc")

a(23,1,L4,"eye","Quảng cáo đánh vào nỗi sợ: \"Bạn có đang thiếu chất mà không biết?\"",
 "Một câu hỏi khiến bạn lo lắng – rồi ngay sau đó là một sản phẩm để \"giải quyết\".",
 ["Đọc quảng cáo xong thấy mình có đủ triệu chứng","Mua sản phẩm vì sợ bỏ lỡ","Lo lắng nhiều hơn sau khi lướt mạng"],
 "đặt mua luôn cho yên tâm.",
 ["Quảng cáo dựa vào nỗi sợ thường theo công thức: nêu triệu chứng phổ biến (mệt, hay quên, rụng tóc) → gợi ý bạn đang mắc bệnh → đưa ra giải pháp duy nhất.",
  "Triệu chứng chung như mệt mỏi có rất nhiều nguyên nhân; chỉ xét nghiệm và thăm khám mới xác định được."],
 ["Khi thấy lo lắng sau quảng cáo: dừng lại 24 giờ trước khi mua","Hỏi: ai đang nói, họ có bán sản phẩm không?","Tìm nguồn độc lập: cơ quan y tế, bác sĩ"],
 "triệu chứng kéo dài cần đi khám để biết nguyên nhân, không tự chẩn đoán qua quảng cáo.",
 "Triệu chứng chung có nhiều nguyên nhân – chỉ thăm khám mới xác định được.",
 "Tài liệu truyền thông sức khỏe về quảng cáo dựa vào nỗi sợ","#TinhTaoTruocQuangCao")

a(23,2,L4,"leaf","Hiệu ứng \"hào quang sức khỏe\": thấy chữ \"tự nhiên\" là tin",
 "Bánh quy \"hữu cơ\" có ít đường, ít năng lượng hơn bánh thường không?",
 ["Chọn đồ ăn vặt vì chữ \"organic\", \"tự nhiên\"","Ăn nhiều hơn vì nghĩ healthy","Không đọc bảng dinh dưỡng"],
 "tin vào nhãn dán mặt trước bao bì.",
 ["Nghiên cứu của Schuldt và Schwarz (2010) ghi nhận người tiêu dùng có xu hướng đánh giá thực phẩm ghi \"hữu cơ\" là ít năng lượng hơn, dù thành phần dinh dưỡng giống nhau.",
  "\"Tự nhiên\", \"hữu cơ\", \"không chất bảo quản\" nói về một khía cạnh, không cho biết lượng đường, muối, chất béo."],
 ["Lật mặt sau đọc bảng dinh dưỡng","So sánh với sản phẩm thường cùng loại","Nhớ: đồ ăn vặt vẫn là đồ ăn vặt"],
 "đọc bảng dinh dưỡng trước, nhãn quảng cáo sau.",
 "Chữ \"hữu cơ\" khiến người mua nghĩ sản phẩm ít năng lượng hơn thực tế.",
 "Schuldt & Schwarz, Judgment and Decision Making (2010)","#HaoQuangSucKhoe")

a(24,1,L4,"shield","Lời chứng thực và ảnh trước – sau: vì sao không phải bằng chứng",
 "\"Chị A dùng 1 tháng đã khỏe hẳn\" – câu chuyện đó chứng minh được gì?",
 ["Tin theo lời kể trong nhóm, livestream","Mua vì người quen giới thiệu","Không hỏi bằng chứng khoa học"],
 "tin vào trải nghiệm của một vài người.",
 ["Một câu chuyện cá nhân không loại trừ được các yếu tố khác: người đó có thể đồng thời thay đổi ăn uống, dùng thuốc, hoặc tự hồi phục.",
  "Thử nghiệm có nhóm đối chứng mới cho biết hiệu quả thực sự. Tại Việt Nam, quảng cáo thực phẩm bảo vệ sức khỏe phải ghi rõ \"không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh\"."],
 ["Hỏi: có nghiên cứu nào, trên bao nhiêu người, so với nhóm nào?","Cảnh giác lời hứa kết quả theo thời gian ngắn","Kiểm tra sản phẩm đã được cấp phép, công bố chưa"],
 "dựa vào bằng chứng từ nghiên cứu và tư vấn chuyên môn, không chỉ lời kể.",
 "Một câu chuyện cá nhân không thay được nghiên cứu có nhóm đối chứng.",
 "Nguyên tắc y học dựa trên bằng chứng; Luật Quảng cáo Việt Nam","#BangChungKhoaHoc")

a(24,2,L4,"bowl","\"Siêu thực phẩm\" – không có món nào làm thay cả bữa ăn",
 "Hạt chia, cải xoăn, nấm linh chi – bạn có đang tìm một món ăn \"thần kỳ\"?",
 ["Mua thực phẩm đắt tiền theo trào lưu","Ăn một món liên tục nhiều tuần","Bỏ qua rau, đậu quen thuộc"],
 "chạy theo món \"hot\" trên mạng.",
 ["\"Siêu thực phẩm\" là thuật ngữ tiếp thị, không phải phân loại khoa học.",
  "Lợi ích sức khỏe đến từ cả chế độ ăn đa dạng; rau, đậu, cá, trái cây địa phương cũng giàu dinh dưỡng mà giá hợp lý."],
 ["Ưu tiên thực phẩm địa phương theo mùa","Đa dạng màu sắc rau quả mỗi ngày","Dùng món \"hot\" như một phần, không thay cả bữa"],
 "đa dạng là chìa khóa – không món ăn nào chứa đủ mọi chất.",
 "\"Siêu thực phẩm\" là thuật ngữ tiếp thị – đa dạng mới là chìa khóa.",
 "Tài liệu dinh dưỡng cộng đồng về chế độ ăn đa dạng","#SieuThucPham")

# ===== TUẦN 4 (tiếp) & 5: THEO ĐỘ TUỔI =====
a(25,1,L5,"dna","Phụ nữ 30–45: sắt và folate là hai vi chất hay bị quên",
 "Đang tuổi làm mẹ, làm việc – cơ thể bạn có đủ sắt và folate?",
 ["Kinh nguyệt nhiều, hay mệt","Có kế hoạch mang thai","Ăn ít rau lá xanh, ít đậu"],
 "chỉ nghĩ đến bổ sung khi đã mang thai.",
 ["CDC khuyến nghị phụ nữ có khả năng mang thai dùng 400 mcg axit folic mỗi ngày để giúp phòng dị tật ống thần kinh ở thai nhi.",
  "Phụ nữ trong độ tuổi sinh sản cần nhiều sắt hơn nam giới do mất máu kinh nguyệt."],
 ["Ăn rau lá xanh đậm, đậu, ngũ cốc tăng cường","Thịt, cá, trứng trong bữa, kèm rau quả giàu vitamin C","Có kế hoạch mang thai: hỏi bác sĩ về axit folic trước khi có thai"],
 "khám tiền hôn nhân, tiền thai sản để được tư vấn bổ sung phù hợp.",
 "CDC: phụ nữ có khả năng mang thai nên dùng 400 mcg axit folic/ngày.",
 "CDC – Folic Acid; NIH ODS – Iron","#DinhDuongTuoi30")

a(25,2,L5,"moon","Tuổi tiền mãn kinh: ăn gì để đi qua giai đoạn chuyển giao?",
 "Bốc hỏa, khó ngủ, tăng cân vòng bụng – bữa ăn có giúp được gì?",
 ["Tăng cân dù ăn như cũ","Khó ngủ, dễ cáu","Lo loãng xương"],
 "ăn kiêng khắt khe hoặc tìm sản phẩm \"cân bằng nội tiết\".",
 ["Quanh thời kỳ mãn kinh, nhu cầu năng lượng thường giảm, mỡ dễ tích ở bụng, xương mất canxi nhanh hơn.",
  "Chế độ ăn giàu rau, đậu, ngũ cốc nguyên hạt, đủ đạm và canxi, kèm tập kháng lực giúp giữ cơ và xương."],
 ["Giảm khẩu phần tinh bột tinh chế, giữ đủ đạm","Canxi từ thực phẩm, vitamin D, vận động chịu lực","Hạn chế rượu, caffeine buổi chiều nếu bốc hỏa, khó ngủ"],
 "triệu chứng ảnh hưởng sinh hoạt nên trao đổi với bác sĩ phụ khoa về các lựa chọn điều trị.",
 "Quanh mãn kinh: đủ đạm, canxi và tập kháng lực giúp giữ cơ, xương.",
 "NIH National Institute on Aging – Menopause; NIH ODS – Calcium","#TienManKinh")

a(26,1,L5,"brain","Người cao tuổi và vitamin B12: dạ dày hấp thu kém dần",
 "Ông bà ăn uống bình thường mà vẫn có thể thiếu B12?",
 ["Người lớn tuổi hay quên, tê tay chân","Dùng thuốc dạ dày lâu ngày","Ăn chay lâu năm"],
 "nghĩ hay quên là \"chuyện của tuổi già\".",
 ["Theo NIH ODS, khoảng 10–30% người cao tuổi bị viêm teo dạ dày, làm giảm hấp thu vitamin B12 từ thực phẩm.",
  "Thiếu B12 có thể gây thiếu máu, tê bì, giảm trí nhớ. Dùng thuốc giảm axit dạ dày, metformin lâu ngày cũng có thể ảnh hưởng."],
 ["Bữa ăn có cá, trứng, sữa, thịt","Người ăn chay: hỏi bác sĩ về nguồn B12","Người cao tuổi có triệu chứng: đề nghị bác sĩ xét nghiệm B12"],
 "xét nghiệm và bổ sung theo chỉ định khi thiếu – B12 dạng bổ sung hấp thu được cả khi dạ dày yếu.",
 "10–30% người cao tuổi hấp thu B12 từ thực phẩm kém.",
 f"{ODS} – Vitamin B12","#B12NguoiCaoTuoi")

a(26,2,L5,"bowl","Trẻ em: bữa ăn đa dạng trước, viên bổ sung sau",
 "Con biếng ăn – vội mua thêm siro, viên bổ có phải là giải pháp đầu tiên?",
 ["Con kén ăn, ít rau","Uống nhiều sữa, nước ngọt thay bữa","Lo con thấp, nhẹ cân"],
 "mua nhiều loại bổ sung cùng lúc cho con.",
 ["Trẻ khỏe mạnh ăn đa dạng thường nhận đủ vi chất từ bữa ăn; bổ sung chỉ cần thiết với một số trường hợp theo chỉ định.",
  "Quá liều sắt là nguyên nhân ngộ độc nguy hiểm ở trẻ nhỏ – cần cất viên bổ sung xa tầm tay trẻ."],
 ["Cho trẻ ăn cùng gia đình, đa dạng màu sắc","Hạn chế nước ngọt, bánh kẹo trước bữa","Đưa trẻ khám dinh dưỡng nếu chậm tăng cân, chiều cao"],
 "mọi viên bổ sung cho trẻ cần theo hướng dẫn của bác sĩ nhi; luôn cất xa tầm tay trẻ.",
 "Cất viên bổ sung có sắt xa tầm tay trẻ – quá liều có thể nguy hiểm.",
 f"{ODS} – Iron; khuyến nghị dinh dưỡng trẻ em","#DinhDuongTreEm")

a(27,1,L4,"shield","Lối sống lành mạnh thường hiệu quả hơn viên uống",
 "Viên đa vitamin mỗi sáng có giúp phòng bệnh tim, ung thư?",
 ["Uống đa vitamin \"cho chắc\"","Nghĩ có viên uống thì ăn uống sao cũng được","Ít vận động, ngủ muộn"],
 "dựa vào viên uống thay vì thay đổi lối sống.",
 ["Năm 2022, Lực lượng Đặc nhiệm Dịch vụ Dự phòng Hoa Kỳ (USPSTF) kết luận chưa đủ bằng chứng rằng đa vitamin giúp phòng bệnh tim mạch hay ung thư ở người khỏe mạnh, và khuyến nghị không dùng beta-carotene, vitamin E cho mục đích này.",
  "Ăn uống đa dạng, vận động, ngủ đủ, không hút thuốc có bằng chứng vững chắc hơn trong phòng bệnh."],
 ["Chọn 1 thói quen lối sống để cải thiện mỗi tháng","Bổ sung khi có lý do rõ ràng: thiếu chất, mang thai, theo chỉ định","Dùng tiền mua viên uống không cần thiết để mua rau, cá, trái cây"],
 "đầu tư vào bữa ăn, vận động và giấc ngủ trước khi tìm đến viên uống.",
 "USPSTF 2022: chưa đủ bằng chứng đa vitamin phòng bệnh tim, ung thư.",
 "USPSTF – Vitamin, Mineral, and Multivitamin Supplementation (2022)","#LoiSongHonVienUong")

a(27,2,L4,"moon","Ngủ thiếu làm bạn thèm ăn hơn",
 "Đêm qua ngủ 5 tiếng – hôm nay bạn có thèm đồ ngọt hơn không?",
 ["Thức khuya làm việc, lướt điện thoại","Hôm sau thèm ăn vặt, đồ ngọt","Khó giảm cân dù ăn kiêng"],
 "chỉ tập trung vào ăn kiêng mà bỏ qua giấc ngủ.",
 ["Nghiên cứu của Spiegel và cộng sự (Annals of Internal Medicine, 2004): ngủ ít làm giảm leptin (hormone no) và tăng ghrelin (hormone đói), kèm tăng cảm giác thèm ăn, nhất là đồ nhiều tinh bột.",
  "Ngủ đủ là một phần của dinh dưỡng lành mạnh."],
 ["Đặt giờ đi ngủ cố định, ngủ đủ 7 giờ trở lên","Tắt màn hình 30–60 phút trước khi ngủ","Ăn tối nhẹ, cách giờ ngủ 2–3 giờ"],
 "người lớn nên ngủ ít nhất 7 giờ mỗi đêm; mất ngủ kéo dài nên đi khám.",
 "Ngủ ít làm giảm hormone no, tăng hormone đói.",
 "Spiegel và cộng sự, Annals of Internal Medicine (2004)","#NguDuAnDung")

a(28,1,L3,"bowl","Đĩa ăn cân bằng: ½ rau quả, ¼ đạm, ¼ tinh bột tốt",
 "Không cần đếm calo – chỉ cần nhìn chiếc đĩa của bạn.",
 ["Cơm nhiều, rau ít","Không biết thế nào là bữa cân bằng","Mệt vì phải tính toán khẩu phần"],
 "ăn theo thói quen gia đình hoặc kiêng hẳn một nhóm chất.",
 ["Mô hình \"Đĩa ăn lành mạnh\" của Trường Y tế Công cộng Harvard: một nửa đĩa là rau và trái cây, một phần tư là đạm lành mạnh, một phần tư là ngũ cốc nguyên hạt; dùng dầu thực vật, uống nước.",
  "Đây là cách hình dung đơn giản, dễ áp dụng với bữa cơm Việt."],
 ["Nửa đĩa rau, canh rau","Một phần tư cá, thịt nạc, đậu phụ, trứng","Một phần tư cơm – có thể trộn gạo lứt"],
 "áp dụng dần cho bữa chính, không cần hoàn hảo mỗi bữa.",
 "Nửa đĩa rau quả, ¼ đạm, ¼ tinh bột tốt.",
 "Harvard T.H. Chan School of Public Health – Healthy Eating Plate","#DiaAnCanBang")

a(28,2,LR,"brain","Nhìn lại tuần 4: tỉnh táo trước quảng cáo, ăn theo từng giai đoạn tuổi",
 "Tuần này bạn có dừng lại trước một quảng cáo khiến mình lo lắng không?",None,None,None,None,
 "trước khi mua bất kỳ sản phẩm sức khỏe nào, chờ 24 giờ và hỏi \"bằng chứng ở đâu?\".",
 "Bữa ăn, giấc ngủ, vận động và sự tỉnh táo trước quảng cáo bảo vệ bạn tốt hơn mọi viên uống.",
 "Tổng hợp các bài ngày 22–28","#NhinLaiTuan4",
 R=["Chế độ ăn hỗ trợ tinh thần, không thay điều trị","Phân biệt đói thật và thèm vì cảm xúc","Quảng cáo đánh vào nỗi sợ: dừng 24 giờ","\"Hữu cơ\", \"tự nhiên\" không có nghĩa ít đường","Lời kể không phải bằng chứng","Không có \"siêu thực phẩm\" thay cả bữa","Phụ nữ 30–45: sắt, folate","Người cao tuổi: B12","Ngủ đủ giúp kiểm soát thèm ăn","Đĩa ăn: ½ rau quả, ¼ đạm, ¼ tinh bột"])

a(29,1,L4,"sun","Nuôi dưỡng tâm trí: vận động, ánh sáng và kết nối",
 "Bạn cho cơ thể ăn ba bữa – còn tâm trí của bạn được \"nuôi\" bằng gì?",
 ["Cả ngày trong nhà, trước màn hình","Ít gặp gỡ bạn bè, người thân","Căng thẳng, khó tập trung"],
 "lướt mạng xã hội để \"thư giãn\".",
 ["WHO khuyến nghị người lớn vận động thể lực mức vừa 150–300 phút/tuần; vận động giúp cải thiện tâm trạng, giấc ngủ và giảm lo âu.",
  "Thời gian ngoài trời, ánh sáng ban ngày và trò chuyện với người thân là những \"dưỡng chất\" cho tinh thần."],
 ["Đi bộ 30 phút ngoài trời, 5 ngày/tuần","Mỗi tuần gặp hoặc gọi điện cho một người thân, bạn bè","Đặt khung giờ không điện thoại mỗi tối"],
 "nếu lo âu, buồn bã kéo dài ảnh hưởng cuộc sống, hãy tìm chuyên gia tâm lý.",
 "WHO: người lớn nên vận động mức vừa 150–300 phút mỗi tuần.",
 "WHO – Guidelines on physical activity and sedentary behaviour (2020)","#NuoiDuongTamTri")

a(29,2,L4,"eye","4 câu hỏi kiểm tra một tin dinh dưỡng trên mạng",
 "Hôm nay đọc \"món X chữa bệnh Y\" – làm sao biết thật hay không?",
 ["Chia sẻ tin sức khỏe trong nhóm gia đình","Tin đồn lan nhanh hơn đính chính","Không biết nguồn nào đáng tin"],
 "tin vì nhiều người chia sẻ.",
 ["Tin sức khỏe đáng tin thường nêu nguồn cụ thể (cơ quan y tế, nghiên cứu có tác giả, năm), nói rõ giới hạn của bằng chứng.",
  "Tin đáng ngờ thường hứa kết quả nhanh, dùng chữ \"thần kỳ\", \"bác sĩ giấu\", và đi kèm sản phẩm để bán."],
 ["Ai nói? – cơ quan y tế, chuyên gia, hay người bán hàng?","Bằng chứng gì? – nghiên cứu trên người, bao nhiêu người?","Có đang bán gì không? Và có nguồn độc lập nói giống vậy không?"],
 "kiểm tra trước khi tin, và trước khi chia sẻ.",
 "Ai nói, bằng chứng gì, có bán gì không, nguồn độc lập nói gì?",
 "Nguyên tắc đánh giá thông tin sức khỏe của NIH và WHO","#KiemTraTinSucKhoe")

a(30,1,L5,"heart","Checklist 10 thói quen dinh dưỡng – bạn đạt mấy điểm?",
 "Tự chấm điểm: bạn đang làm được bao nhiêu trong 10 thói quen này?",
 ["Không biết bắt đầu thay đổi từ đâu","Thay đổi nhiều thứ cùng lúc rồi bỏ cuộc","Cần một danh sách đơn giản"],
 "thay đổi mọi thứ cùng lúc trong một tuần.",
 ["Thay đổi bền vững thường đến từ những bước nhỏ, lặp lại đều đặn.",
  "10 thói quen: uống nước đều, nửa đĩa rau, cá 2 lần/tuần, đạm mỗi bữa, giảm đồ uống ngọt, muối dưới 5 g, ăn chậm, ngủ đủ, vận động 150 phút/tuần, đọc nhãn trước khi mua."],
 ["Chấm điểm 10 thói quen trên","Chọn 1 thói quen chưa làm được để bắt đầu tuần này","Duy trì 3–4 tuần rồi thêm thói quen tiếp theo"],
 "bắt đầu nhỏ, giữ đều – đó là cách thay đổi lâu dài.",
 "10 thói quen nhỏ, mỗi lần thêm một – thay đổi bền vững.",
 "Tổng hợp từ WHO, NIH ODS, EFSA","#Checklist10ThoiQuen")

a(30,2,LR,"leaf","Khép lại 30 ngày: hiểu dinh dưỡng để tự chăm sóc mình",
 "30 ngày – bạn đã hiểu cơ thể mình cần gì hơn chưa?",None,None,None,None,
 "tháng sau trang sẽ đi sâu vào từng nhóm: dinh dưỡng cho phụ nữ tuổi 40, cho người cao tuổi, đọc nhãn thực phẩm – theo dõi trang để không bỏ lỡ nhé.",
 "Hiểu dinh dưỡng là bước đầu tiên để không bị dẫn dắt bởi quảng cáo.",
 "Tổng hợp chuỗi 30 ngày Hiểu Về Dinh Dưỡng","#HieuDinhDuong30Ngay",
 R=["Tuần 1 – Nước: đủ, sạch, đúng lúc","Tuần 2 – Hấp thu và liều dùng: không phải càng nhiều càng tốt","Tuần 3 – Não, khớp, ruột, gan, xương, cơ: cùng một nền tảng bữa ăn đa dạng","Tuần 4 – Tâm trí, tỉnh táo trước quảng cáo, dinh dưỡng theo tuổi","Lối sống lành mạnh thường hiệu quả hơn viên uống"])

if __name__=="__main__":
    from datetime import date
    out=build("DD",date(2026,12,3),X,"🥗 HIỂU VỀ DINH DƯỠNG",
      "💚 Theo dõi trang Hiểu Về Dinh Dưỡng để hiểu cơ thể và ăn uống đúng hơn mỗi ngày. Lưu bài lại để áp dụng, và bình luận kể thói quen ăn uống bạn muốn thay đổi nhé!",
      "Bài viết chia sẻ kiến thức tham khảo, không thay thế tư vấn của bác sĩ, chuyên gia dinh dưỡng.",
      ["#HieuVeDinhDuong","#DinhDuongKhoaHoc"],"dd.json")
    import re,collections
    c=collections.Counter((p['d'],p['id'][-4:]) for p in out)
    print(len(out),[k for k,v in c.items() if v>1])
    for p in out:
        m=re.findall(BAD,p['caption'])
        if m: print('BAD',p['id'],m)
