from common import *
X=[]
def a(d,s,lab,ic,T,H,P,U,S,A,K,F,src,tag,W=None,R=None):
    X.append(dict(d=d,s=s,lab=lab,ic=ic,T=T,H=H,P=P,U=U,S=S,A=A,K=K,F=F,src=src,tag=tag,W=W,R=R))
L1,L2,L3,L4,L5,LR="ĐAU, MỎI, MẤT NGỦ","TIM MẠCH & CHUYỂN HÓA","SỨC KHỎE PHỤ NỮ","MŨI HỌNG & GIÁC QUAN","TINH THẦN & PHÒNG NGỪA","NHÌN LẠI TUẦN"
NHS="Dịch vụ Y tế Quốc gia Anh (NHS)"

# ===== TUẦN 1 =====
a(1,1,L1,"brain","Đau đầu như có vòng siết quanh trán – đau đầu do căng thẳng",
 "Chiều nào cũng đau đầu âm ỉ hai bên thái dương – bạn đã thử nghỉ đúng cách chưa?",
 ["Đau âm ỉ, như bị siết quanh đầu","Hay xuất hiện chiều tối, sau ngày làm việc căng","Kèm mỏi cổ vai gáy"],
 "uống thuốc giảm đau ngay khi thấy đau, ngày nào cũng uống.",
 ["Theo NHS, đau đầu do căng thẳng là loại đau đầu phổ biến nhất, thường cảm giác như có dải băng siết quanh đầu, liên quan căng thẳng, tư thế, thiếu ngủ, bỏ bữa, thiếu nước.",
  "Phần lớn không nguy hiểm, nhưng dùng thuốc giảm đau quá thường xuyên lại có thể gây đau đầu kéo dài."],
 ["Uống đủ nước, không bỏ bữa","Nghỉ ngắn mỗi giờ, thả lỏng vai gáy","Ngủ đúng giờ, đi bộ nhẹ mỗi ngày"],
 "điều chỉnh lối sống trước, dùng thuốc giảm đau đúng liều và không dùng thường xuyên.",
 "Đau đầu do căng thẳng là loại đau đầu phổ biến nhất.",
 f"{NHS} – Tension headaches","#DauDauCangThang",
 W="Đau đầu dữ dội đột ngột, kèm sốt cứng cổ, yếu liệt, nói khó, nhìn mờ: cần đi cấp cứu ngay.")

a(1,2,L1,"pill","Đau đầu vì… thuốc giảm đau? Khi uống thuốc quá thường xuyên",
 "Tuần nào cũng uống thuốc giảm đau vài lần – mà đau đầu càng dày hơn?",
 ["Gần như ngày nào cũng đau đầu","Uống thuốc thấy đỡ, vài giờ sau lại đau","Luôn mang theo vỉ thuốc trong túi"],
 "tăng liều hoặc đổi sang thuốc mạnh hơn.",
 ["NHS cho biết dùng thuốc giảm đau thông thường từ 15 ngày/tháng trở lên (hoặc một số loại khác từ 10 ngày/tháng) có thể gây đau đầu do lạm dụng thuốc.",
  "Cách xử lý thường là ngưng hoặc giảm thuốc theo hướng dẫn bác sĩ – cơn đau có thể tăng tạm thời trước khi cải thiện."],
 ["Ghi nhật ký: ngày đau, ngày uống thuốc","Đếm số ngày dùng thuốc mỗi tháng","Mang nhật ký đến bác sĩ để được hướng dẫn"],
 "không tự ngưng thuốc điều trị dự phòng; trao đổi với bác sĩ để có kế hoạch phù hợp.",
 "Dùng thuốc giảm đau ≥15 ngày/tháng có thể gây đau đầu do lạm dụng thuốc.",
 f"{NHS} – Medication overuse headaches","#DauDauDoThuoc")

a(2,1,L1,"muscle","Cổ vai gáy cứng đờ sau một ngày ngồi máy tính",
 "Cúi xem điện thoại 1 tiếng – cổ bạn đang \"gánh\" bao nhiêu sức nặng?",
 ["Mỏi, cứng cổ vai gáy cuối ngày","Ngồi máy tính nhiều giờ liền","Hay cúi xem điện thoại"],
 "đấm bóp mạnh, bẻ cổ kêu răng rắc.",
 ["Theo NHS, đau cổ thường do tư thế xấu, ngồi lâu một tư thế, căng cơ – và phần lớn cải thiện sau vài tuần với vận động nhẹ nhàng.",
  "Giữ cổ hoàn toàn bất động thường không giúp hồi phục nhanh hơn; vận động nhẹ, đều đặn mới có ích."],
 ["Màn hình ngang tầm mắt, lưng tựa ghế","Mỗi 30–60 phút đứng dậy, xoay vai, nghiêng cổ nhẹ","Đưa điện thoại lên ngang mắt thay vì cúi"],
 "đau cổ kèm tê yếu tay, đau lan xuống tay, hoặc sau chấn thương cần đi khám.",
 "Đau cổ thường cải thiện nhờ vận động nhẹ và điều chỉnh tư thế.",
 f"{NHS} – Neck pain","#CoVaiGay")

a(2,2,L1,"eye","Quy tắc 20-20-20 cho đôi mắt dán vào màn hình",
 "Cuối ngày mắt khô, cay, mờ – bạn đã chớp mắt bao nhiêu lần trong giờ qua?",
 ["Mắt khô, cay, mỏi cuối ngày","Nhìn mờ sau nhiều giờ màn hình","Đau đầu vùng trán"],
 "nhỏ thuốc nhỏ mắt liên tục mà không thay đổi thói quen.",
 ["Học viện Nhãn khoa Hoa Kỳ (AAO) cho biết khi nhìn màn hình, chúng ta chớp mắt ít hơn, khiến mắt khô và mỏi.",
  "AAO khuyên áp dụng quy tắc 20-20-20: cứ mỗi 20 phút, nhìn vật cách khoảng 20 feet (6 mét) trong 20 giây."],
 ["Đặt nhắc nhở mỗi 20 phút","Màn hình cách mắt khoảng một sải tay","Giảm độ chói, tránh ánh sáng chiếu thẳng vào màn hình"],
 "khám mắt định kỳ; nhìn mờ kéo dài, đau mắt, đỏ mắt cần gặp bác sĩ nhãn khoa.",
 "20-20-20: mỗi 20 phút, nhìn xa 6 mét trong 20 giây.",
 "American Academy of Ophthalmology – Computers, Digital Devices and Eye Strain","#MoiMatManHinh")

a(3,1,L1,"bone","Đau lưng dưới: nằm nghỉ hay vận động?",
 "Đau lưng là nằm im cả ngày – cách này có giúp lưng hồi phục nhanh hơn?",
 ["Đau lưng sau khi bê đồ, cúi lâu","Ngồi nhiều, ít vận động","Sợ cử động vì đau"],
 "nằm nghỉ nhiều ngày, đợi hết đau mới vận động lại.",
 ["NHS khuyên người đau lưng nên tiếp tục hoạt động nhẹ nhàng càng sớm càng tốt; nằm nghỉ lâu có thể làm lưng cứng và hồi phục chậm hơn.",
  "Phần lớn đau lưng dưới cải thiện trong vài tuần."],
 ["Đi bộ nhẹ, làm việc nhà nhẹ trong khả năng","Chườm ấm hoặc lạnh để giảm đau","Khi bê đồ: gập gối, giữ vật sát người"],
 "duy trì vận động nhẹ; tập luyện đều đặn giúp phòng tái phát.",
 "Đau lưng: vận động nhẹ sớm giúp hồi phục tốt hơn nằm nghỉ lâu.",
 f"{NHS} – Back pain","#DauLung",
 W="Đau lưng kèm tê vùng hậu môn – sinh dục, tiểu tiện mất kiểm soát, sốt, sụt cân: cần đi khám ngay.")

a(3,2,L1,"joint","Tê ngón tay về đêm: hội chứng ống cổ tay",
 "Nửa đêm tê rần ngón cái, ngón trỏ, phải vẩy tay mới đỡ – bạn có gặp?",
 ["Tê, châm chích ngón cái, trỏ, giữa","Tê nhiều về đêm","Cầm nắm đồ vật yếu dần"],
 "xoa dầu nóng, chờ tự hết.",
 ["Theo NHS, hội chứng ống cổ tay do dây thần kinh giữa ở cổ tay bị chèn ép; hay gặp ở người làm việc lặp lại bằng tay, phụ nữ mang thai, người có bệnh tuyến giáp, đái tháo đường.",
  "Đeo nẹp cổ tay ban đêm giúp giữ cổ tay thẳng, giảm triệu chứng ở nhiều người."],
 ["Nghỉ tay xen kẽ khi làm việc lặp lại","Giữ cổ tay thẳng khi gõ phím, cầm điện thoại","Hỏi bác sĩ về nẹp cổ tay ban đêm"],
 "triệu chứng kéo dài, yếu tay, teo cơ ngón cái cần khám để điều trị kịp thời.",
 "Tê ngón cái, trỏ, giữa về đêm là dấu hiệu thường gặp của hội chứng ống cổ tay.",
 f"{NHS} – Carpal tunnel syndrome","#TeTay")

a(4,1,L1,"moon","Mất ngủ: liệu pháp nhận thức hành vi được khuyên dùng trước thuốc ngủ",
 "Nằm 1 tiếng vẫn không ngủ được – bạn có đang vô tình \"dạy\" não thức trên giường?",
 ["Khó ngủ, hay thức giấc giữa đêm","Nằm trên giường lướt điện thoại","Sợ đi ngủ vì sợ mất ngủ"],
 "tự mua thuốc ngủ hoặc nằm cố trên giường.",
 ["Trường Môn Y khoa Hoa Kỳ (ACP, 2016) khuyến nghị liệu pháp nhận thức hành vi cho mất ngủ (CBT-I) là điều trị đầu tay cho người lớn bị mất ngủ mạn tính.",
  "CBT-I gồm giờ ngủ – dậy cố định, chỉ lên giường khi buồn ngủ, rời giường nếu không ngủ được, điều chỉnh suy nghĩ lo âu về giấc ngủ."],
 ["Dậy cùng một giờ mỗi ngày, kể cả cuối tuần","Không ngủ được sau khoảng 20 phút: rời giường, làm việc nhẹ, buồn ngủ mới quay lại","Giường chỉ để ngủ – không làm việc, lướt điện thoại"],
 "mất ngủ kéo dài trên 3 tháng nên gặp bác sĩ để được đánh giá và hướng dẫn CBT-I.",
 "ACP khuyến nghị CBT-I là điều trị đầu tay cho mất ngủ mạn tính.",
 "Qaseem và cộng sự, Annals of Internal Medicine (2016) – ACP guideline","#MatNgu")

a(4,2,L1,"lungs","Ngáy to, ngủ dậy vẫn mệt – có thể là ngưng thở khi ngủ",
 "Người nhà kể bạn ngáy rồi \"im bặt\" vài giây – đừng bỏ qua.",
 ["Ngáy to, có lúc ngừng thở rồi thở hắt","Ngủ đủ giờ vẫn buồn ngủ ban ngày","Sáng dậy đau đầu, khô miệng"],
 "nghĩ ngáy là chuyện bình thường.",
 ["Theo NHS, ngưng thở khi ngủ do tắc nghẽn là khi đường thở bị hẹp hoặc đóng lại trong lúc ngủ, làm gián đoạn hơi thở nhiều lần.",
  "Tình trạng này liên quan tăng nguy cơ tăng huyết áp, đột quỵ và tai nạn do buồn ngủ."],
 ["Ghi âm tiếng ngáy hoặc hỏi người ngủ cùng","Giảm cân nếu thừa cân, hạn chế rượu buổi tối","Thử nằm nghiêng khi ngủ"],
 "nghi ngờ ngưng thở khi ngủ cần đi khám để được đo đa ký giấc ngủ.",
 "Ngưng thở khi ngủ liên quan tăng huyết áp và đột quỵ.",
 f"{NHS} – Sleep apnoea","#NguyThoKhiNgu")

a(5,1,L1,"gut","Táo bón: chất xơ, nước và vận động trước khi nghĩ đến thuốc",
 "3–4 ngày mới đi tiêu một lần – bạn đã nghĩ đến thói quen hằng ngày chưa?",
 ["Đi tiêu ít hơn 3 lần/tuần","Phân cứng, phải rặn","Ngồi nhiều, ít uống nước"],
 "dùng thuốc nhuận tràng thường xuyên.",
 ["Viện Quốc gia về Đái tháo đường, Tiêu hóa và Bệnh thận Hoa Kỳ (NIDDK) cho biết táo bón thường cải thiện khi tăng chất xơ, uống đủ nước và vận động.",
  "Không nhịn khi có cảm giác muốn đi tiêu; tạo thói quen đi vệ sinh vào một giờ cố định, như sau bữa sáng."],
 ["Thêm rau, trái cây, đậu, ngũ cốc nguyên hạt","Uống nước đều trong ngày","Đi bộ 20–30 phút mỗi ngày"],
 "không lạm dụng thuốc nhuận tràng kéo dài khi chưa hỏi bác sĩ.",
 "Táo bón thường cải thiện nhờ chất xơ, nước và vận động.",
 "NIDDK – Treatment for Constipation","#TaoBon",
 W="Đi tiêu ra máu, sụt cân không rõ lý do, thay đổi thói quen đi tiêu kéo dài ở người trên 45 tuổi: cần đi khám.")

a(5,2,L1,"gut","Hội chứng ruột kích thích: bụng \"khó ở\" mỗi khi căng thẳng",
 "Họp quan trọng là đau bụng, đi ngoài – ruột của bạn có đang phản ứng với stress?",
 ["Đau bụng, đầy hơi, đỡ sau đi tiêu","Lúc táo bón, lúc tiêu chảy","Nặng hơn khi căng thẳng"],
 "kiêng đủ thứ món theo lời truyền miệng.",
 ["NIDDK mô tả hội chứng ruột kích thích (IBS) là rối loạn chức năng ruột với đau bụng tái diễn kèm thay đổi thói quen đi tiêu, liên quan tương tác giữa ruột và não.",
  "Điều chỉnh ăn uống (như chế độ ăn ít FODMAP có hướng dẫn), quản lý căng thẳng và vận động có thể giúp giảm triệu chứng."],
 ["Ghi nhật ký món ăn và triệu chứng","Ăn chậm, đều bữa","Tập thở chậm, đi bộ để giảm căng thẳng"],
 "chẩn đoán IBS cần bác sĩ loại trừ bệnh khác; chế độ ăn kiêng đặc biệt nên có chuyên gia dinh dưỡng hướng dẫn.",
 "IBS liên quan tương tác ruột – não; căng thẳng có thể làm triệu chứng nặng hơn.",
 "NIDDK – Irritable Bowel Syndrome","#RuotKichThich")

a(6,1,L2,"drop","Mệt, da xanh, rụng tóc – thiếu máu thiếu sắt ở phụ nữ",
 "Lúc nào cũng mệt, leo cầu thang là hụt hơi – bạn đã xét nghiệm máu chưa?",
 ["Mệt mỏi kéo dài, hụt hơi","Da xanh, móng tay giòn","Kinh nguyệt nhiều"],
 "nghĩ mệt là do bận rộn, uống thêm cà phê.",
 ["Theo NHS, thiếu máu thiếu sắt thường gặp ở phụ nữ có kinh nguyệt nhiều, mang thai, hoặc ăn ít thực phẩm giàu sắt.",
  "Chỉ xét nghiệm máu mới xác định được thiếu máu và nguyên nhân."],
 ["Ghi lại số ngày hành kinh, mức độ ra máu","Ăn thịt, cá, đậu, rau xanh kèm trái cây giàu vitamin C","Hỏi bác sĩ xét nghiệm công thức máu, ferritin"],
 "không tự uống viên sắt khi chưa xét nghiệm; kinh nguyệt quá nhiều cần khám phụ khoa.",
 "Phụ nữ kinh nguyệt nhiều dễ thiếu máu thiếu sắt – xét nghiệm máu để biết chắc.",
 f"{NHS} – Iron deficiency anaemia","#ThieuMauThieuSat")

a(6,2,L2,"heart","Đứng dậy là tối sầm mắt: hạ huyết áp tư thế",
 "Ngồi lâu đứng bật dậy là choáng váng, tối sầm – có nguy hiểm không?",
 ["Choáng váng khi đứng dậy nhanh","Tối sầm mắt vài giây","Hay gặp sau khi ngủ dậy, trời nóng"],
 "đứng bật dậy và cố đi tiếp.",
 ["NHS cho biết hạ huyết áp tư thế là khi huyết áp giảm lúc đứng lên, gây chóng mặt, có thể ngất. Thiếu nước, một số thuốc, nằm lâu là nguyên nhân thường gặp.",
  "Người cao tuổi dễ té ngã do tình trạng này."],
 ["Ngồi dậy từ từ, ngồi ở mép giường vài giây rồi mới đứng","Uống đủ nước, nhất là khi trời nóng","Khi choáng: ngồi xuống ngay"],
 "choáng váng thường xuyên, ngất, hoặc đang dùng thuốc huyết áp cần trao đổi với bác sĩ.",
 "Đứng dậy từ từ và uống đủ nước giúp giảm choáng khi đổi tư thế.",
 f"{NHS} – Low blood pressure (hypotension)","#ChoangKhiDungDay")

a(7,1,L3,"clock","Đau bụng kinh: khi nào là bình thường, khi nào cần khám",
 "Tháng nào cũng đau quặn phải nghỉ làm – có phải \"con gái ai cũng vậy\"?",
 ["Đau bụng dưới mỗi kỳ kinh","Phải nghỉ làm, nghỉ học","Thuốc giảm đau thông thường không đỡ"],
 "chịu đựng vì nghĩ là chuyện bình thường.",
 ["NHS cho biết đau bụng kinh nhẹ là phổ biến; chườm ấm, vận động nhẹ và thuốc giảm đau thông thường có thể giúp.",
  "Đau dữ dội, ảnh hưởng sinh hoạt có thể liên quan lạc nội mạc tử cung, u xơ tử cung – cần được khám."],
 ["Chườm ấm bụng dưới","Vận động nhẹ: đi bộ, yoga","Ghi lịch kinh và mức độ đau"],
 "đau bụng kinh nặng dần, đau ngoài kỳ kinh, đau khi quan hệ cần khám phụ khoa.",
 "Đau bụng kinh nặng ảnh hưởng sinh hoạt không phải điều nên chịu đựng.",
 f"{NHS} – Period pain; Endometriosis","#DauBungKinh")

a(7,2,LR,"brain","Nhìn lại tuần 1: những cơn đau quen thuộc",
 "Tuần này cơ thể bạn đã \"lên tiếng\" ở đâu nhiều nhất?",None,None,None,None,
 "chọn 1 thói quen: đứng dậy mỗi 30–60 phút, hoặc dậy cùng giờ mỗi ngày.",
 "Nhiều cơn đau quen thuộc cải thiện nhờ thay đổi thói quen nhỏ.",
 "Tổng hợp các bài ngày 1–7","#NhinLaiTuan1",
 R=["Đau đầu căng thẳng: nước, bữa ăn, nghỉ ngắn","Thuốc giảm đau ≥15 ngày/tháng có thể gây đau đầu","Cổ vai gáy: tư thế và vận động nhẹ","Mắt: quy tắc 20-20-20","Đau lưng: vận động nhẹ sớm","Mất ngủ: CBT-I là lựa chọn đầu tay","Ngáy ngừng thở: đi khám","Táo bón, ruột kích thích: chất xơ, nhật ký, giảm stress","Mệt kéo dài: xét nghiệm máu"])

# ===== TUẦN 2: TIM MẠCH & CHUYỂN HÓA =====
a(8,1,L2,"heart","Huyết áp từ 130/80 – ngưỡng nhiều người chưa biết",
 "Lần cuối bạn đo huyết áp là khi nào?",
 ["Chưa từng đo huyết áp","Thỉnh thoảng đau đầu, nghĩ do mệt","Gia đình có người cao huyết áp"],
 "chỉ đo khi thấy khó chịu.",
 ["Theo Hiệp hội Tim mạch Hoa Kỳ (AHA), huyết áp từ 130/80 mmHg trở lên được xếp vào tăng huyết áp; huyết áp bình thường dưới 120/80.",
  "Tăng huyết áp thường không có triệu chứng, nên đo định kỳ là cách duy nhất để biết."],
 ["Đo huyết áp ít nhất mỗi năm một lần","Giảm muối, tăng rau quả, vận động đều","Hạn chế rượu bia, không hút thuốc"],
 "người có chỉ số cao cần theo dõi và điều trị theo hướng dẫn bác sĩ.",
 "AHA: huyết áp từ 130/80 mmHg được xếp vào tăng huyết áp.",
 "American Heart Association – Understanding Blood Pressure Readings","#HuyetAp")

a(8,2,L2,"heart","Đo huyết áp tại nhà đúng cách – 5 lỗi hay gặp",
 "Vừa leo cầu thang xong đo ngay – con số đó có đáng tin?",
 ["Đo ngay sau khi vận động, uống cà phê","Vừa đo vừa nói chuyện","Bắp tay đặt thấp, vòng bít quá chật"],
 "đo bất kỳ lúc nào và tin ngay con số.",
 ["AHA hướng dẫn: không uống cà phê, hút thuốc, vận động trong 30 phút trước đo; ngồi nghỉ 5 phút, lưng tựa, chân chạm sàn; bắp tay đặt ngang tim.",
  "Đo 2 lần cách nhau 1 phút, vào cùng giờ mỗi ngày, ghi lại kết quả."],
 ["Chọn vòng bít vừa cỡ bắp tay","Đo buổi sáng trước khi uống thuốc và buổi tối","Ghi kết quả mang theo khi tái khám"],
 "dùng máy đo bắp tay đã được kiểm định; máy cổ tay dễ sai số nếu đặt sai vị trí.",
 "Ngồi nghỉ 5 phút, bắp tay ngang tim, không nói chuyện khi đo.",
 "American Heart Association – Monitoring Your Blood Pressure at Home","#DoHuyetApTaiNha")

a(9,1,L2,"scale","Tiền đái tháo đường: giai đoạn có thể đảo ngược",
 "Đường huyết \"hơi cao\" mà chưa phải tiểu đường – đó là cơ hội để thay đổi.",
 ["Xét nghiệm đường huyết hơi cao","Vòng bụng to, ít vận động","Gia đình có người đái tháo đường"],
 "nghĩ chưa bị bệnh nên chưa cần thay đổi.",
 ["Theo Hiệp hội Đái tháo đường Hoa Kỳ (ADA), HbA1c 5,7–6,4% là tiền đái tháo đường; từ 6,5% là đái tháo đường.",
  "Nghiên cứu Chương trình Phòng ngừa Đái tháo đường (Knowler và cộng sự, NEJM 2002): thay đổi lối sống giúp giảm 58% nguy cơ tiến triển thành đái tháo đường týp 2."],
 ["Giảm 5–7% cân nặng nếu thừa cân","Vận động 150 phút/tuần","Giảm đồ uống ngọt, tinh bột tinh chế"],
 "xét nghiệm đường huyết định kỳ nếu có yếu tố nguy cơ; theo dõi cùng bác sĩ.",
 "Thay đổi lối sống giúp giảm 58% nguy cơ tiến triển thành đái tháo đường týp 2.",
 "Knowler và cộng sự, NEJM (2002); ADA – Standards of Care","#TienDaiThaoDuong")

a(9,2,L2,"drop","Khát nhiều, tiểu nhiều, sụt cân – dấu hiệu đường huyết cao",
 "Uống nước liên tục mà vẫn khát, đêm dậy đi tiểu nhiều lần – đừng chủ quan.",
 ["Khát nhiều, tiểu nhiều","Sụt cân không rõ lý do","Vết thương lâu lành, nhìn mờ"],
 "nghĩ do thời tiết nóng, uống nhiều nước.",
 ["NIDDK liệt kê các triệu chứng của đái tháo đường: khát và tiểu nhiều, mệt mỏi, nhìn mờ, sụt cân không rõ nguyên nhân, vết thương lâu lành.",
  "Nhiều người đái tháo đường týp 2 không có triệu chứng rõ trong nhiều năm."],
 ["Ghi lại các triệu chứng và thời gian xuất hiện","Đi xét nghiệm đường huyết, HbA1c","Thừa cân, trên 35 tuổi: tầm soát định kỳ"],
 "có triệu chứng nghi ngờ cần đi khám sớm để xét nghiệm.",
 "Khát nhiều, tiểu nhiều, sụt cân là dấu hiệu cần xét nghiệm đường huyết.",
 "NIDDK – Symptoms & Causes of Diabetes","#DauHieuTieuDuong")

a(10,1,L2,"flask","Mỡ máu cao: không đau, không mệt – chỉ xét nghiệm mới biết",
 "Người gầy có bị mỡ máu cao không?",
 ["Chưa từng xét nghiệm mỡ máu","Nghĩ người gầy thì không bị","Ăn nhiều đồ chiên, thịt mỡ"],
 "chỉ xét nghiệm khi có triệu chứng.",
 ["AHA khuyên người lớn từ 20 tuổi kiểm tra cholesterol mỗi 4–6 năm nếu nguy cơ thấp; thường xuyên hơn nếu có yếu tố nguy cơ.",
  "Mỡ máu cao thường không có triệu chứng và có thể gặp ở người không thừa cân do yếu tố di truyền."],
 ["Xét nghiệm mỡ máu định kỳ","Thay mỡ động vật bằng dầu thực vật, cá","Vận động đều, không hút thuốc"],
 "điều trị mỡ máu theo đánh giá nguy cơ tim mạch tổng thể của bác sĩ.",
 "Mỡ máu cao thường không triệu chứng – xét nghiệm định kỳ là cách để biết.",
 "American Heart Association – How To Get Your Cholesterol Tested","#MoMau")

a(10,2,L2,"scale","Vòng eo phụ nữ châu Á từ 80 cm: tín hiệu nên chú ý",
 "Cân nặng không đổi mà quần chật ở eo – điều đó nói gì?",
 ["Bụng to dần dù cân nặng ổn","Ngồi nhiều, ít vận động","Sau sinh, sau 35 tuổi vòng eo tăng"],
 "chỉ nhìn số cân.",
 ["Mỡ bụng (mỡ nội tạng) liên quan đến nguy cơ đái tháo đường, tim mạch cao hơn.",
  "Liên đoàn Đái tháo đường Quốc tế (IDF) dùng ngưỡng vòng eo từ 80 cm ở phụ nữ châu Á là một yếu tố của hội chứng chuyển hóa."],
 ["Đo vòng eo ngang rốn, buổi sáng, thở ra nhẹ","Vận động 150 phút/tuần, thêm tập kháng lực","Giảm đồ ngọt, rượu bia"],
 "vòng eo lớn kèm huyết áp, đường huyết, mỡ máu cao cần được bác sĩ đánh giá.",
 "IDF: vòng eo từ 80 cm ở phụ nữ châu Á là yếu tố nguy cơ chuyển hóa.",
 "International Diabetes Federation – Consensus worldwide definition of the metabolic syndrome","#VongEo")

a(11,1,L2,"heart","Tim đập nhanh, hồi hộp – khi nào cần lo?",
 "Đang ngồi yên bỗng tim đập thình thịch – có phải bệnh tim?",
 ["Hồi hộp, tim đập mạnh từng lúc","Sau cà phê, khi căng thẳng","Thức khuya, mất ngủ"],
 "lo lắng hoặc bỏ qua hoàn toàn.",
 ["Theo NHS, đánh trống ngực thường vô hại, có thể do căng thẳng, caffeine, rượu, thiếu ngủ, thay đổi nội tiết.",
  "Đôi khi là dấu hiệu rối loạn nhịp tim, cường giáp, thiếu máu – cần khám nếu kéo dài hoặc kèm triệu chứng khác."],
 ["Ghi lại thời điểm, thời gian kéo dài, hoàn cảnh","Giảm caffeine, rượu; ngủ đủ","Tập thở chậm khi căng thẳng"],
 "đánh trống ngực kéo dài, thường xuyên cần khám để đo điện tim.",
 "Đánh trống ngực thường vô hại nhưng cần khám nếu kéo dài hoặc kèm triệu chứng.",
 f"{NHS} – Heart palpitations","#HoiHopTimDapNhanh",
 W="Đánh trống ngực kèm đau ngực, khó thở, ngất, chóng mặt nhiều: gọi cấp cứu 115 ngay.")

a(11,2,L2,"heart","Nhồi máu cơ tim ở phụ nữ: không phải lúc nào cũng đau ngực dữ dội",
 "Buồn nôn, khó thở, đau lưng, đau hàm – có thể là tim đang báo động?",
 ["Mệt bất thường vài ngày","Khó thở, buồn nôn, vã mồ hôi","Đau lưng, đau hàm, đau tay"],
 "nghĩ là đau dạ dày, mệt do làm việc.",
 ["AHA cho biết triệu chứng phổ biến nhất ở cả nam và nữ là đau, tức ngực; nhưng phụ nữ hay gặp hơn các triệu chứng khác như khó thở, buồn nôn, đau lưng hoặc hàm.",
  "Vì triệu chứng không điển hình, phụ nữ thường đến viện muộn hơn."],
 ["Biết các dấu hiệu, chia sẻ với người thân","Kiểm soát huyết áp, đường huyết, mỡ máu","Không hút thuốc, vận động đều"],
 "nghi ngờ nhồi máu cơ tim: gọi cấp cứu 115 ngay, không tự lái xe đến viện.",
 "Phụ nữ hay gặp khó thở, buồn nôn, đau lưng – hàm khi nhồi máu cơ tim.",
 "American Heart Association – Heart Attack Symptoms in Women","#TimMachPhuNu")

a(12,1,L3,"shield","Mệt, tăng cân, sợ lạnh – suy giáp hay gặp ở phụ nữ",
 "Ăn ít mà vẫn tăng cân, lúc nào cũng mệt và lạnh – bạn đã kiểm tra tuyến giáp?",
 ["Mệt mỏi, buồn ngủ","Tăng cân, táo bón","Sợ lạnh, da khô, tóc rụng"],
 "nghĩ do tuổi tác, căng thẳng.",
 ["Theo NIDDK, suy giáp là khi tuyến giáp không sản xuất đủ hormone; triệu chứng có thể gồm mệt mỏi, tăng cân, sợ lạnh, táo bón, da khô.",
  "Suy giáp gặp ở phụ nữ nhiều hơn nam giới; xét nghiệm máu TSH giúp chẩn đoán."],
 ["Ghi lại các triệu chứng kéo dài","Hỏi bác sĩ về xét nghiệm chức năng tuyến giáp","Không tự dùng sản phẩm \"bổ giáp\" chứa i-ốt liều cao"],
 "chẩn đoán và điều trị tuyến giáp cần theo dõi của bác sĩ nội tiết.",
 "Suy giáp gặp ở phụ nữ nhiều hơn – xét nghiệm TSH giúp chẩn đoán.",
 "NIDDK – Hypothyroidism","#SuyGiap")

a(12,2,L3,"shield","Hồi hộp, sụt cân, run tay – có thể là cường giáp",
 "Ăn nhiều vẫn sụt cân, tay run, dễ cáu – đừng vội nghĩ do stress.",
 ["Sụt cân dù ăn nhiều","Tim nhanh, run tay, đổ mồ hôi","Khó ngủ, dễ cáu gắt"],
 "nghĩ do áp lực công việc.",
 ["Theo NIDDK, cường giáp là khi tuyến giáp sản xuất quá nhiều hormone, có thể gây sụt cân, tim nhanh, run tay, lo âu, khó ngủ.",
  "Bệnh Basedow (Graves) là nguyên nhân thường gặp, hay gặp ở phụ nữ."],
 ["Ghi lại cân nặng, nhịp tim lúc nghỉ","Đi khám nếu triệu chứng kéo dài","Không tự ý bổ sung i-ốt"],
 "cường giáp cần được chẩn đoán và điều trị sớm để bảo vệ tim và xương.",
 "Sụt cân, tim nhanh, run tay có thể là dấu hiệu cường giáp.",
 "NIDDK – Hyperthyroidism","#CuongGiap")

a(13,1,L2,"kidney","Sỏi thận: uống đủ nước là bước phòng ngừa quan trọng",
 "Cơn đau quặn lưng lan xuống bụng dưới – có thể là sỏi thận?",
 ["Ít uống nước, nước tiểu sẫm","Ăn mặn, nhiều thịt","Đã từng bị sỏi thận"],
 "chỉ uống nhiều nước khi đã đau.",
 ["NIDDK cho biết uống đủ nước là cách quan trọng giúp phòng sỏi thận; người từng bị sỏi có nguy cơ tái phát.",
  "Giảm muối và cân đối đạm động vật cũng giúp giảm nguy cơ một số loại sỏi."],
 ["Uống nước đều để nước tiểu vàng nhạt","Giảm muối, đồ chế biến sẵn","Người từng bị sỏi: hỏi bác sĩ chế độ ăn phù hợp loại sỏi"],
 "đau quặn dữ dội, sốt, tiểu ra máu cần đi khám ngay.",
 "Uống đủ nước là bước quan trọng phòng sỏi thận.",
 "NIDDK – Eating, Diet, & Nutrition for Kidney Stones","#SoiThan")

a(13,2,L3,"drop","Tiểu buốt, tiểu rắt – nhiễm trùng tiểu ở phụ nữ",
 "Đi tiểu buốt rát, mắc tiểu liên tục – vì sao phụ nữ hay bị?",
 ["Tiểu buốt, tiểu rắt","Nước tiểu đục, có mùi","Hay tái phát"],
 "nhịn tiểu khi bận, uống ít nước.",
 ["NHS cho biết nhiễm trùng đường tiết niệu phổ biến ở phụ nữ do niệu đạo ngắn hơn, vi khuẩn dễ đi vào bàng quang.",
  "Thường cần kháng sinh theo chỉ định của bác sĩ; nước ép nam việt quất chưa có bằng chứng chắc chắn giúp điều trị."],
 ["Uống đủ nước, không nhịn tiểu","Vệ sinh từ trước ra sau","Đi tiểu sau quan hệ"],
 "tiểu buốt kèm sốt, đau lưng, ớn lạnh, hoặc đang mang thai cần đi khám ngay.",
 "Phụ nữ dễ nhiễm trùng tiểu do niệu đạo ngắn.",
 f"{NHS} – Urinary tract infections (UTIs)","#NhiemTrungTieu")

a(14,1,L2,"bone","Nặng chân, nổi gân xanh – giãn tĩnh mạch chân",
 "Cuối ngày chân nặng, sưng mắt cá – nghề đứng lâu có phải nguyên nhân?",
 ["Đứng hoặc ngồi lâu cả ngày","Chân nặng, mỏi, chuột rút về đêm","Thấy gân xanh nổi ngoằn ngoèo"],
 "xoa bóp mạnh hoặc bỏ qua.",
 ["NHS cho biết giãn tĩnh mạch hay gặp ở phụ nữ, người đứng lâu, thừa cân, mang thai, có tiền sử gia đình.",
  "Vận động, nâng chân khi nghỉ, tránh đứng một chỗ quá lâu có thể giúp giảm triệu chứng."],
 ["Đi lại, nhón gót mỗi 30 phút khi phải đứng lâu","Nâng chân cao hơn tim khi nghỉ","Duy trì cân nặng hợp lý"],
 "hỏi bác sĩ về vớ áp lực phù hợp; sưng đau đỏ nóng một bên chân cần khám ngay.",
 "Vận động và nâng chân giúp giảm triệu chứng giãn tĩnh mạch.",
 f"{NHS} – Varicose veins","#GianTinhMach")

a(14,2,LR,"heart","Nhìn lại tuần 2: những con số thầm lặng",
 "Bạn đã biết huyết áp, đường huyết, mỡ máu của mình chưa?",None,None,None,None,
 "đặt lịch khám sức khỏe, đo huyết áp, đường huyết, mỡ máu trong tháng này.",
 "Huyết áp, đường huyết, mỡ máu thường không có triệu chứng – chỉ đo mới biết.",
 "Tổng hợp các bài ngày 8–14","#NhinLaiTuan2",
 R=["Huyết áp từ 130/80 là tăng huyết áp (AHA)","Đo huyết áp tại nhà: ngồi nghỉ 5 phút, tay ngang tim","Tiền đái tháo đường: lối sống giảm 58% nguy cơ","Khát nhiều, tiểu nhiều: xét nghiệm đường huyết","Mỡ máu: xét nghiệm định kỳ","Vòng eo từ 80 cm: chú ý","Phụ nữ nhồi máu cơ tim có thể không đau ngực điển hình","Tuyến giáp: suy giáp, cường giáp","Nhiễm trùng tiểu, sỏi thận: uống đủ nước"])

# ===== TUẦN 3: PHỤ NỮ & GIÁC QUAN =====
a(15,1,L3,"shield","Tầm soát ung thư cổ tử cung: xét nghiệm HPV từ tuổi 30",
 "Lần cuối bạn khám phụ khoa, làm xét nghiệm tầm soát là khi nào?",
 ["Chưa từng làm xét nghiệm tầm soát","Ngại đi khám phụ khoa","Nghĩ không có triệu chứng là không sao"],
 "chỉ đi khám khi có triệu chứng.",
 ["WHO (2021) khuyến nghị phụ nữ tầm soát ung thư cổ tử cung bằng xét nghiệm HPV từ 30 tuổi, lặp lại mỗi 5–10 năm.",
  "Ung thư cổ tử cung giai đoạn sớm thường không có triệu chứng; tầm soát giúp phát hiện tổn thương tiền ung thư."],
 ["Hỏi cơ sở y tế về xét nghiệm HPV, Pap","Ghi ngày tầm soát vào lịch","Tìm hiểu về tiêm vắc xin HPV cho con gái, con trai"],
 "tầm soát định kỳ ngay cả khi khỏe mạnh; ra máu bất thường cần khám ngay.",
 "WHO: tầm soát ung thư cổ tử cung bằng xét nghiệm HPV từ 30 tuổi, mỗi 5–10 năm.",
 "WHO guideline for screening and treatment of cervical pre-cancer lesions (2021)","#TamSoatCoTuCung")

a(15,2,L3,"heart","Tầm soát ung thư vú: chụp nhũ ảnh 2 năm/lần từ tuổi 40",
 "Bạn có biết khuyến nghị mới về tuổi bắt đầu chụp nhũ ảnh?",
 ["Chưa từng chụp nhũ ảnh","Chỉ tự sờ khi tắm","Gia đình có người bị ung thư vú"],
 "đợi sờ thấy khối u mới đi khám.",
 ["Năm 2024, Lực lượng Đặc nhiệm Dịch vụ Dự phòng Hoa Kỳ (USPSTF) khuyến nghị phụ nữ 40–74 tuổi chụp nhũ ảnh tầm soát 2 năm/lần.",
  "Người có tiền sử gia đình, đột biến gen cần kế hoạch tầm soát riêng với bác sĩ."],
 ["Làm quen với cảm giác bình thường của ngực mình","Ghi lại thay đổi: khối cứng, lõm da, tiết dịch núm vú","Hỏi bác sĩ lịch tầm soát phù hợp"],
 "bất kỳ thay đổi bất thường ở vú cần đi khám, không chờ đến lịch tầm soát.",
 "USPSTF 2024: phụ nữ 40–74 tuổi chụp nhũ ảnh tầm soát 2 năm/lần.",
 "USPSTF – Breast Cancer: Screening (2024)","#TamSoatUngThuVu")

a(16,1,L3,"sun","Bốc hỏa, đổ mồ hôi đêm – cơ thể bước vào tiền mãn kinh",
 "Đang ngồi bỗng nóng bừng mặt, đêm đổ mồ hôi ướt áo – bạn có gặp?",
 ["Bốc hỏa, nóng bừng mặt cổ","Đổ mồ hôi đêm, khó ngủ","Kinh nguyệt thất thường"],
 "cố chịu hoặc tìm sản phẩm theo lời mách.",
 ["Theo Viện Lão hóa Quốc gia Hoa Kỳ (NIA), bốc hỏa là triệu chứng phổ biến quanh thời kỳ mãn kinh, có thể kéo dài nhiều năm.",
  "Mặc nhiều lớp mỏng, giữ phòng ngủ mát, hạn chế đồ cay, rượu, caffeine có thể giúp; có các lựa chọn điều trị hiệu quả từ bác sĩ."],
 ["Mặc nhiều lớp áo mỏng, dễ cởi","Giữ phòng ngủ thoáng mát","Ghi lại yếu tố làm bốc hỏa nặng hơn"],
 "triệu chứng ảnh hưởng chất lượng sống nên trao đổi với bác sĩ về lựa chọn điều trị.",
 "Bốc hỏa là triệu chứng phổ biến quanh mãn kinh – có lựa chọn điều trị hiệu quả.",
 "National Institute on Aging – Hot Flashes","#BocHoa")

a(16,2,L3,"bone","Loãng xương – \"căn bệnh thầm lặng\" cho đến khi gãy xương",
 "Thấp đi vài phân, lưng còng dần – xương bạn có đang yếu đi?",
 ["Sau mãn kinh, ít vận động","Gia đình có người gãy xương hông","Dùng corticoid dài ngày"],
 "chỉ nghĩ đến xương khi đã gãy.",
 ["USPSTF khuyến nghị tầm soát loãng xương cho phụ nữ từ 65 tuổi, và phụ nữ sau mãn kinh dưới 65 tuổi có yếu tố nguy cơ.",
  "Loãng xương thường không có triệu chứng; đo mật độ xương giúp phát hiện sớm."],
 ["Vận động chịu lực: đi bộ, leo cầu thang, tập kháng lực","Đủ canxi, vitamin D từ thực phẩm và ánh nắng","Phòng té ngã trong nhà: đèn sáng, sàn khô"],
 "hỏi bác sĩ về đo mật độ xương nếu có yếu tố nguy cơ.",
 "Loãng xương thường không triệu chứng – đo mật độ xương giúp phát hiện sớm.",
 "USPSTF – Osteoporosis to Prevent Fractures: Screening","#LoangXuong")

a(17,1,L1,"joint","Bước chân đầu tiên buổi sáng đau nhói gót – viêm cân gan chân",
 "Sáng ra đặt chân xuống đất là đau gót, đi vài bước lại đỡ – vì sao?",
 ["Đau gót chân buổi sáng","Đứng lâu, đi giày đế mỏng","Tăng cân gần đây"],
 "chịu đựng hoặc đi chân đất trên nền cứng.",
 ["NHS cho biết viêm cân gan chân là nguyên nhân thường gặp gây đau gót, đau nhiều nhất khi mới bước đi sau nghỉ.",
  "Nghỉ ngơi, giãn cơ bắp chân và lòng bàn chân, đi giày có đệm gót giúp cải thiện."],
 ["Giãn bắp chân với tường 2–3 lần/ngày","Lăn chai nước lạnh dưới lòng bàn chân","Đi giày có đệm, tránh đi chân đất trên nền cứng"],
 "đau không cải thiện sau vài tuần tự chăm sóc nên gặp bác sĩ hoặc chuyên viên vật lý trị liệu.",
 "Giãn cơ và giày có đệm giúp cải thiện viêm cân gan chân.",
 f"{NHS} – Plantar fasciitis","#DauGotChan")

a(17,2,L1,"muscle","Chuột rút bắp chân lúc nửa đêm",
 "Đang ngủ bỗng bắp chân co cứng, đau điếng – làm gì cho nhanh hết?",
 ["Chuột rút về đêm","Đứng, đi nhiều trong ngày","Mang thai, lớn tuổi"],
 "xoa dầu, chờ tự hết.",
 ["NHS cho biết chuột rút chân thường vô hại, hay gặp ở người lớn tuổi, phụ nữ mang thai, người vận động nhiều; nhiều trường hợp không rõ nguyên nhân.",
  "Kéo giãn cơ khi bị chuột rút và giãn cơ đều đặn trước khi ngủ có thể giúp."],
 ["Khi bị: duỗi thẳng chân, kéo mũi bàn chân về phía người","Giãn bắp chân trước khi ngủ","Uống đủ nước trong ngày"],
 "chuột rút thường xuyên, kèm yếu cơ, sưng chân cần hỏi bác sĩ – một số thuốc có thể gây chuột rút.",
 "Kéo giãn cơ là cách xử lý nhanh khi chuột rút.",
 f"{NHS} – Leg cramps","#ChuotRut")

a(18,1,L4,"brain","Quay cuồng khi trở mình – chóng mặt tư thế lành tính",
 "Nằm xuống hoặc trở mình là trời đất quay cuồng vài giây – có nguy hiểm?",
 ["Chóng mặt quay khi đổi tư thế đầu","Kéo dài vài giây đến một phút","Buồn nôn kèm theo"],
 "nằm im nhiều ngày, uống thuốc tiền đình kéo dài.",
 ["Theo NHS, chóng mặt kịch phát tư thế lành tính (BPPV) do các tinh thể nhỏ trong tai trong bị lệch chỗ, gây chóng mặt khi cử động đầu.",
  "Bác sĩ có thể thực hiện các động tác đặc biệt như thủ thuật Epley để đưa tinh thể về vị trí, thường hiệu quả."],
 ["Ngồi dậy, đổi tư thế chậm","Ngồi xuống ngay khi chóng mặt để tránh ngã","Đi khám tai mũi họng hoặc thần kinh để được chẩn đoán"],
 "chóng mặt kèm nói khó, yếu liệt, nhìn đôi, đau đầu dữ dội cần cấp cứu ngay.",
 "BPPV thường điều trị hiệu quả bằng thủ thuật do bác sĩ thực hiện.",
 f"{NHS} – Benign paroxysmal positional vertigo (BPPV)","#ChongMatTuThe")

a(18,2,L4,"eye","Ù tai – tiếng ve kêu trong đầu khi đêm yên tĩnh",
 "Đêm yên tĩnh nghe tiếng rè rè trong tai – bạn đã bao giờ gặp?",
 ["Nghe tiếng ù, rè, vo ve","Rõ hơn khi yên tĩnh","Khó ngủ, khó tập trung"],
 "ngoáy tai, bỏ qua.",
 ["NHS cho biết ù tai thường gặp, có thể liên quan tiếp xúc tiếng ồn, ráy tai, nhiễm trùng tai, giảm thính lực theo tuổi, căng thẳng.",
  "Nhiều trường hợp cải thiện theo thời gian; âm thanh nền nhẹ khi ngủ có thể giúp dễ chịu hơn."],
 ["Không dùng tăm bông ngoáy sâu","Giảm âm lượng tai nghe, tránh tiếng ồn lớn","Mở âm thanh nhẹ khi ngủ"],
 "ù tai một bên, kèm giảm thính lực đột ngột, chóng mặt, hoặc nghe theo nhịp mạch cần đi khám.",
 "Ù tai thường gặp; ù một bên kèm mất thính lực đột ngột cần khám ngay.",
 f"{NHS} – Tinnitus","#UTai")

a(19,1,L4,"lungs","Hắt hơi, sổ mũi mỗi sáng – viêm mũi dị ứng",
 "Sáng nào thức dậy cũng hắt hơi liên tục – do thời tiết hay dị ứng?",
 ["Hắt hơi, ngứa mũi, chảy nước mũi trong","Nặng hơn khi dọn nhà, có bụi","Ngứa mắt kèm theo"],
 "dùng thuốc xịt co mạch nhiều ngày liền.",
 ["NHS cho biết viêm mũi dị ứng do phản ứng với bụi nhà, lông thú, phấn hoa, nấm mốc; rửa mũi bằng nước muối và tránh tác nhân có thể giúp.",
  "Thuốc xịt co mạch không nên dùng quá vài ngày vì có thể gây nghẹt mũi nặng hơn."],
 ["Giặt chăn gối bằng nước nóng hằng tuần","Rửa mũi bằng nước muối sinh lý","Lau nhà bằng khăn ẩm, giữ phòng thông thoáng"],
 "hỏi dược sĩ, bác sĩ về thuốc phù hợp; không tự dùng thuốc xịt co mạch kéo dài.",
 "Thuốc xịt co mạch dùng quá vài ngày có thể gây nghẹt mũi nặng hơn.",
 f"{NHS} – Allergic rhinitis","#ViemMuiDiUng")

a(19,2,L4,"lungs","Viêm xoang: phần lớn tự khỏi, không phải lúc nào cũng cần kháng sinh",
 "Nghẹt mũi, đau nhức vùng mặt sau cảm – có cần kháng sinh ngay?",
 ["Nghẹt mũi, đau vùng trán, gò má","Sau cảm lạnh vài ngày","Dịch mũi đặc"],
 "tự mua kháng sinh uống.",
 ["NHS cho biết viêm xoang thường do virus và thường tự cải thiện trong khoảng 2–3 tuần.",
  "Kháng sinh chỉ cần khi bác sĩ nghi do vi khuẩn; dùng không cần thiết làm tăng kháng thuốc."],
 ["Rửa mũi bằng nước muối","Nghỉ ngơi, uống đủ nước","Chườm ấm vùng mặt"],
 "triệu chứng trên 3 tuần, sốt cao, sưng quanh mắt, đau đầu dữ dội cần đi khám.",
 "Viêm xoang thường do virus và tự cải thiện trong 2–3 tuần.",
 f"{NHS} – Sinusitis","#ViemXoang")

a(20,1,L4,"shield","Cúm mùa không phải cảm thường – tiêm vắc xin mỗi năm",
 "Sốt cao, đau mỏi khắp người, nằm bẹp vài ngày – đó là cúm, không phải cảm.",
 ["Sốt cao đột ngột, đau cơ","Mệt rã rời","Nhà có người già, trẻ nhỏ"],
 "coi cúm như cảm thường, đi làm khi đang sốt.",
 ["WHO khuyến nghị tiêm vắc xin cúm hằng năm, đặc biệt cho phụ nữ mang thai, người cao tuổi, người có bệnh mạn tính, nhân viên y tế.",
  "Virus cúm thay đổi mỗi năm nên vắc xin cũng được cập nhật hằng năm."],
 ["Tiêm vắc xin cúm hằng năm","Rửa tay, che miệng khi ho","Ốm thì nghỉ ở nhà, tránh lây cho người khác"],
 "cúm kèm khó thở, đau ngực, lú lẫn, sốt cao không giảm cần đi khám ngay.",
 "WHO khuyến nghị tiêm vắc xin cúm hằng năm cho nhóm nguy cơ.",
 "WHO – Influenza (seasonal) fact sheet","#VacXinCum")

a(20,2,L4,"lungs","Ho kéo dài trên 3 tuần – đừng chỉ uống siro",
 "Ho dai dẳng cả tháng không dứt – bạn đã đi khám chưa?",
 ["Ho kéo dài nhiều tuần","Ho nhiều về đêm","Đã uống nhiều loại siro"],
 "uống hết loại siro này đến loại khác.",
 ["NHS khuyên đi khám nếu ho kéo dài trên 3 tuần.",
  "Ho kéo dài có thể do trào ngược, hen, viêm mũi xoang chảy dịch xuống họng, thuốc huyết áp nhóm ức chế men chuyển, hoặc bệnh phổi cần được đánh giá."],
 ["Ghi lại: ho khan hay có đờm, thời điểm ho","Liệt kê thuốc đang dùng","Không hút thuốc, tránh khói bụi"],
 "ho ra máu, sụt cân, khó thở, sốt kéo dài cần khám ngay.",
 "Ho kéo dài trên 3 tuần cần đi khám.",
 f"{NHS} – Cough","#HoKeoDai")

a(21,1,L4,"lungs","Đau họng: khi nào tự chăm sóc, khi nào cần khám",
 "Đau rát họng sau một đêm máy lạnh – có cần uống kháng sinh?",
 ["Rát họng, nuốt đau","Khàn tiếng","Nói nhiều, ngủ phòng lạnh"],
 "tự mua kháng sinh.",
 ["NHS cho biết đau họng thường do virus và cải thiện trong khoảng một tuần.",
  "Súc họng nước muối ấm, uống đủ nước, nghỉ ngơi giúp dễ chịu hơn."],
 ["Súc họng nước muối ấm","Uống nước ấm, nghỉ giọng","Giữ ẩm phòng ngủ"],
 "khó thở, khó nuốt nước bọt, sốt cao, đau họng trên một tuần cần đi khám.",
 "Đau họng thường do virus và cải thiện trong khoảng một tuần.",
 f"{NHS} – Sore throat","#DauHong")

a(21,2,LR,"shield","Nhìn lại tuần 3: sức khỏe phụ nữ và những dấu hiệu nhỏ",
 "Bạn đã đặt lịch tầm soát cho mình chưa?",None,None,None,None,
 "đặt một lịch khám phụ khoa hoặc tầm soát trong 3 tháng tới.",
 "Tầm soát định kỳ giúp phát hiện sớm khi chưa có triệu chứng.",
 "Tổng hợp các bài ngày 15–21","#NhinLaiTuan3",
 R=["Tầm soát cổ tử cung: xét nghiệm HPV từ 30 tuổi","Nhũ ảnh 2 năm/lần từ 40 tuổi (USPSTF 2024)","Bốc hỏa: có lựa chọn điều trị","Loãng xương: đo mật độ xương khi có nguy cơ","Đau gót, chuột rút: giãn cơ","Chóng mặt tư thế: thủ thuật Epley","Ù tai một bên đột ngột: khám ngay","Viêm mũi dị ứng, viêm xoang, đau họng: phần lớn tự chăm sóc","Ho trên 3 tuần: đi khám"])

# ===== TUẦN 4: TINH THẦN & PHÒNG NGỪA =====
a(22,1,L5,"brain","Kiệt sức vì công việc – WHO đã gọi tên",
 "Sáng thứ Hai mở mắt đã thấy mệt, làm gì cũng không còn hứng thú?",
 ["Mệt mỏi, cạn năng lượng","Ngày càng xa cách, tiêu cực với công việc","Hiệu quả làm việc giảm"],
 "cố gắng làm nhiều hơn để \"bù\".",
 ["WHO đưa kiệt sức (burnout) vào Bảng phân loại bệnh tật quốc tế ICD-11 như một hiện tượng nghề nghiệp, do căng thẳng công việc kéo dài chưa được quản lý tốt.",
  "Ba biểu hiện chính: cạn kiệt năng lượng, xa cách hoặc tiêu cực với công việc, giảm hiệu quả."],
 ["Đặt ranh giới giờ làm, giờ nghỉ","Ngủ đủ, vận động, gặp gỡ người thân","Trao đổi với quản lý về khối lượng công việc"],
 "nếu kiệt sức kéo dài ảnh hưởng sức khỏe, hãy tìm chuyên gia tâm lý.",
 "WHO công nhận kiệt sức là hiện tượng nghề nghiệp trong ICD-11.",
 "WHO – Burn-out an \"occupational phenomenon\" (2019)","#KietSuc")

a(22,2,L5,"heart","Lo âu kéo dài – khi lo lắng không còn là \"bình thường\"",
 "Lo đủ thứ chuyện, đầu óc không lúc nào nghỉ – bạn có đang kiệt sức vì lo?",
 ["Lo lắng nhiều chuyện, khó dừng","Bồn chồn, mất ngủ, khó tập trung","Kéo dài nhiều tháng"],
 "tự nhủ \"cố lên\", không chia sẻ với ai.",
 ["NHS mô tả rối loạn lo âu lan tỏa là tình trạng lo lắng về nhiều việc, khó kiểm soát, kéo dài, ảnh hưởng sinh hoạt.",
  "Liệu pháp tâm lý như CBT và các phương pháp điều trị khác có hiệu quả; vận động, ngủ đủ, giảm caffeine, rượu cũng giúp."],
 ["Viết ra điều đang lo, phân loại việc làm được và không làm được","Tập thở chậm 5 phút mỗi ngày","Chia sẻ với người tin tưởng"],
 "lo âu ảnh hưởng công việc, gia đình hơn vài tuần nên gặp bác sĩ hoặc chuyên gia tâm lý.",
 "Lo âu kéo dài có thể điều trị hiệu quả bằng liệu pháp tâm lý.",
 f"{NHS} – Generalised anxiety disorder in adults","#LoAu")

a(23,1,L5,"brain","Buồn chán trên 2 tuần – hai câu hỏi nên tự hỏi",
 "Hai tuần qua, bạn có thường thấy buồn, mất hứng thú với những điều từng yêu thích?",
 ["Buồn, trống rỗng phần lớn thời gian","Mất hứng thú với việc từng thích","Mệt, khó ngủ hoặc ngủ quá nhiều"],
 "nghĩ do mình yếu đuối, cố giấu.",
 ["Bảng câu hỏi PHQ-2 – công cụ sàng lọc đơn giản – hỏi hai điều trong 2 tuần qua: có thường buồn, chán nản, tuyệt vọng không; có ít hứng thú hoặc niềm vui khi làm việc không.",
  "Trầm cảm là bệnh có thể điều trị; nhận ra sớm và tìm hỗ trợ là bước quan trọng."],
 ["Trả lời thật lòng hai câu hỏi trên","Kể với một người bạn tin tưởng","Đặt lịch gặp bác sĩ hoặc chuyên gia tâm lý"],
 "nếu có ý nghĩ làm hại bản thân, hãy liên hệ ngay người thân hoặc cơ sở y tế gần nhất.",
 "Trầm cảm là bệnh có thể điều trị – nhận ra sớm là bước đầu tiên.",
 "Kroenke và cộng sự, Medical Care (2003) – PHQ-2; WHO – Depression fact sheet","#TramCam")

a(23,2,L5,"gut","Căng thẳng \"đi\" vào cơ thể: đau đầu, đau dạ dày, mất ngủ",
 "Đi khám nhiều nơi không ra bệnh, mà vẫn đau – có thể là căng thẳng?",
 ["Đau đầu, đau vai gáy, đau bụng không rõ nguyên nhân","Mất ngủ, dễ cáu","Ăn uống thất thường"],
 "chỉ điều trị từng triệu chứng riêng lẻ.",
 ["Căng thẳng kéo dài ảnh hưởng nhiều hệ cơ quan: thần kinh, tiêu hóa, tim mạch, miễn dịch.",
  "Quản lý căng thẳng bằng vận động, giấc ngủ, kết nối xã hội và kỹ thuật thư giãn là một phần của chăm sóc sức khỏe."],
 ["Vận động 30 phút mỗi ngày","Mỗi ngày 10 phút không điện thoại để thở, đi dạo","Giữ kết nối với bạn bè, gia đình"],
 "khi đã loại trừ bệnh thực thể, hãy cân nhắc hỗ trợ tâm lý.",
 "Căng thẳng kéo dài ảnh hưởng nhiều hệ cơ quan trong cơ thể.",
 "American Psychological Association – Stress effects on the body","#CangThang")

a(24,1,L5,"shield","Răng miệng: chải 2 lần/ngày, mỗi lần 2 phút",
 "Bạn chải răng bao lâu mỗi lần – 30 giây hay 2 phút?",
 ["Chải vội buổi sáng","Không dùng chỉ nha khoa","Lâu chưa khám răng"],
 "chải mạnh, chải ngang cho nhanh.",
 ["Hiệp hội Nha khoa Hoa Kỳ (ADA) khuyên chải răng 2 lần/ngày, mỗi lần 2 phút với kem đánh răng có fluoride, và làm sạch kẽ răng hằng ngày.",
  "Thay bàn chải mỗi 3–4 tháng hoặc khi lông bàn chải xơ."],
 ["Hẹn giờ 2 phút khi chải","Dùng chỉ nha khoa hoặc bàn chải kẽ mỗi tối","Khám răng định kỳ"],
 "đau răng, sưng nướu, hơi thở hôi kéo dài cần khám nha khoa.",
 "ADA: chải răng 2 lần/ngày, mỗi lần 2 phút với kem có fluoride.",
 "American Dental Association – Home Oral Care","#RangMieng")

a(24,2,L5,"drop","Chảy máu chân răng khi chải – dấu hiệu viêm nướu",
 "Nhổ kem đánh răng thấy lẫn máu – có nên ngừng chải chỗ đó?",
 ["Chảy máu khi chải răng","Nướu đỏ, sưng","Hơi thở có mùi"],
 "tránh chải chỗ chảy máu.",
 ["Viện Quốc gia Nghiên cứu Nha khoa và Sọ mặt Hoa Kỳ (NIDCR) cho biết chảy máu nướu là dấu hiệu sớm của bệnh nướu do mảng bám.",
  "Viêm nướu giai đoạn sớm có thể cải thiện nhờ chải răng, làm sạch kẽ răng đúng cách và lấy cao răng."],
 ["Tiếp tục chải nhẹ nhàng bằng bàn chải lông mềm","Làm sạch kẽ răng mỗi ngày","Hẹn nha sĩ lấy cao răng"],
 "chảy máu kéo dài, nướu tụt, răng lung lay cần khám nha khoa sớm.",
 "Chảy máu nướu là dấu hiệu sớm của bệnh nướu do mảng bám.",
 "NIDCR – Periodontal (Gum) Disease","#ChayMauChanRang")

a(25,1,L5,"sun","Kem chống nắng mỗi ngày – kể cả khi trời râm",
 "Trời âm u, ngồi văn phòng – có cần thoa kem chống nắng?",
 ["Chỉ thoa khi đi biển","Thoa một lần buổi sáng rồi thôi","Hay đi xe máy giữa trưa"],
 "bỏ qua chống nắng khi trời không nắng gắt.",
 ["Viện Da liễu Hoa Kỳ (AAD) khuyên dùng kem chống nắng phổ rộng, SPF 30 trở lên, chống nước, thoa lại mỗi 2 giờ khi ở ngoài trời.",
  "Tia UV vẫn có thể đến da khi trời râm; chống nắng giúp giảm nguy cơ ung thư da và lão hóa da."],
 ["Thoa đủ lượng lên mặt, cổ, tay 15 phút trước khi ra ngoài","Mặc áo dài tay, đội mũ rộng vành, đeo kính","Thoa lại sau khi đổ mồ hôi hoặc mỗi 2 giờ"],
 "kết hợp kem chống nắng với che chắn và tránh nắng giữa trưa.",
 "AAD: kem chống nắng phổ rộng SPF 30+, thoa lại mỗi 2 giờ.",
 "American Academy of Dermatology – How to select a sunscreen","#ChongNang")

a(25,2,L5,"eye","Nốt ruồi thay đổi – quy tắc ABCDE",
 "Nốt ruồi trên người bạn có thay đổi gì gần đây không?",
 ["Nốt ruồi to ra, đổi màu","Bờ không đều","Ngứa, chảy máu"],
 "tự đốt, tự tẩy nốt ruồi.",
 ["AAD hướng dẫn quy tắc ABCDE nhận diện dấu hiệu đáng ngờ của u hắc tố: A – không đối xứng, B – bờ không đều, C – màu không đồng nhất, D – đường kính lớn hơn khoảng 6 mm, E – thay đổi theo thời gian.",
  "Phát hiện sớm giúp điều trị hiệu quả hơn."],
 ["Tự kiểm tra da mỗi tháng, chụp ảnh nốt ruồi để so sánh","Nhờ người thân xem vùng lưng","Không tự đốt, tẩy nốt ruồi"],
 "nốt ruồi có dấu hiệu ABCDE cần khám da liễu.",
 "ABCDE: không đối xứng, bờ không đều, màu lạ, đường kính lớn, thay đổi.",
 "American Academy of Dermatology – What to look for: ABCDEs of melanoma","#NotRuoi")

a(26,1,L5,"flask","Khám sức khỏe định kỳ tuổi 35–45: những chỉ số nên biết",
 "Bạn biết chỉ số sức khỏe của chiếc xe máy rõ hơn của chính mình?",
 ["Lâu rồi chưa khám tổng quát","Không nhớ kết quả lần khám trước","Chỉ đi khám khi ốm"],
 "đợi có bệnh mới đi khám.",
 ["Các chỉ số cơ bản thường được khuyến nghị theo dõi ở tuổi trung niên: huyết áp, cân nặng – vòng eo, đường huyết, mỡ máu; với phụ nữ thêm tầm soát cổ tử cung, ung thư vú theo độ tuổi.",
  "Lịch khám cụ thể phụ thuộc yếu tố nguy cơ, tiền sử gia đình – nên trao đổi với bác sĩ."],
 ["Lập sổ theo dõi các chỉ số qua từng năm","Ghi tiền sử bệnh của bố mẹ, anh chị em","Đặt lịch khám tổng quát mỗi năm"],
 "giữ lại kết quả xét nghiệm các năm để bác sĩ so sánh xu hướng.",
 "Huyết áp, đường huyết, mỡ máu, tầm soát ung thư – những chỉ số nên theo dõi.",
 "USPSTF – Recommendations for adults; AHA","#KhamDinhKy")

a(26,2,L5,"shield","Tiêm phòng không chỉ cho trẻ em: người lớn cũng cần",
 "Mũi uốn ván gần nhất của bạn là khi nào?",
 ["Không nhớ lịch tiêm","Nghĩ tiêm phòng chỉ dành cho trẻ nhỏ","Chuẩn bị mang thai"],
 "chỉ tiêm khi có dịch.",
 ["Theo CDC, người lớn cần tiêm nhắc uốn ván – bạch hầu (Td hoặc Tdap) mỗi 10 năm, và tiêm vắc xin cúm hằng năm.",
  "Phụ nữ chuẩn bị mang thai nên hỏi bác sĩ về các mũi cần thiết như sởi – quai bị – rubella."],
 ["Tìm lại sổ tiêm chủng","Hỏi bác sĩ các mũi tiêm phù hợp độ tuổi","Đặt nhắc lịch tiêm nhắc"],
 "lập kế hoạch tiêm chủng cho cả gia đình cùng bác sĩ.",
 "CDC: người lớn tiêm nhắc uốn ván – bạch hầu mỗi 10 năm.",
 "CDC – Adult Immunization Schedule","#TiemPhongNguoiLon")

a(27,1,L5,"clock","Ngồi lâu – đứng dậy mỗi 30–60 phút",
 "Hôm nay bạn đã ngồi bao nhiêu tiếng liên tục?",
 ["Ngồi văn phòng 8 tiếng","Về nhà lại ngồi xem điện thoại","Mỏi lưng, tê chân"],
 "nghĩ tập thể dục buổi tối là đủ bù.",
 ["WHO khuyến nghị người lớn hạn chế thời gian ngồi lâu và thay bằng hoạt động thể chất ở bất kỳ cường độ nào.",
  "Ngồi lâu liên quan đến nguy cơ bệnh tim mạch, đái tháo đường; xen kẽ đứng dậy vận động giúp giảm tác hại."],
 ["Đặt nhắc đứng dậy mỗi 30–60 phút","Nghe điện thoại khi đứng hoặc đi lại","Đi bộ sau bữa trưa 10 phút"],
 "kết hợp giảm ngồi lâu với vận động 150–300 phút/tuần theo WHO.",
 "WHO: hạn chế ngồi lâu, thay bằng vận động ở bất kỳ cường độ nào.",
 "WHO – Guidelines on physical activity and sedentary behaviour (2020)","#NgoiLau")

a(27,2,L5,"muscle","7.000 bước mỗi ngày – con số từ nghiên cứu",
 "Không cần 10.000 bước – vậy bao nhiêu bước là có lợi?",
 ["Nghĩ phải đi 10.000 bước mới có ích","Ngại đi bộ vì không đủ thời gian","Ít vận động"],
 "bỏ cuộc vì không đạt 10.000 bước.",
 ["Nghiên cứu của Paluch và cộng sự (JAMA Network Open, 2021) trên người trung niên: đi từ 7.000 bước/ngày trở lên liên quan nguy cơ tử vong thấp hơn 50–70% so với dưới 7.000 bước.",
  "Đây là nghiên cứu quan sát; mỗi bước thêm vẫn có lợi so với không vận động."],
 ["Đo số bước hiện tại trong một tuần","Mỗi tuần tăng thêm khoảng 1.000 bước/ngày","Đi bộ sau bữa ăn, đi cầu thang thay thang máy"],
 "tăng dần theo sức mình; người có bệnh tim, khớp nên hỏi bác sĩ mức phù hợp.",
 "Từ 7.000 bước/ngày liên quan nguy cơ tử vong thấp hơn 50–70% ở người trung niên.",
 "Paluch và cộng sự, JAMA Network Open (2021)","#DiBo7000Buoc")

a(28,1,L5,"pill","Tủ thuốc gia đình: hạn dùng, cất xa trẻ, không dùng lại kháng sinh thừa",
 "Tủ thuốc nhà bạn có vỉ thuốc nào đã hết hạn từ lâu?",
 ["Thuốc cũ để lẫn lộn, không nhớ công dụng","Để thuốc trong tầm với của trẻ","Giữ lại kháng sinh thừa lần sau dùng"],
 "dùng lại thuốc cũ khi có triệu chứng giống lần trước.",
 ["Thuốc hết hạn có thể giảm hiệu quả; một số thuốc bảo quản sai (nóng, ẩm) có thể hỏng trước hạn.",
  "Kháng sinh cần dùng đúng chỉ định, đủ liều; tự dùng lại kháng sinh thừa góp phần gây kháng thuốc."],
 ["Kiểm tra tủ thuốc 6 tháng/lần, loại bỏ thuốc hết hạn","Cất thuốc nơi khô mát, có khóa hoặc trên cao","Ghi nhãn công dụng, ngày mở lên hộp thuốc"],
 "hỏi dược sĩ cách loại bỏ thuốc an toàn; không tự dùng kháng sinh khi chưa có chỉ định.",
 "Không tự dùng lại kháng sinh thừa – góp phần gây kháng thuốc.",
 "WHO – Antimicrobial resistance fact sheet; FDA – Disposal of unused medicines","#TuThuocGiaDinh")

a(28,2,LR,"heart","Nhìn lại tuần 4: tinh thần, phòng ngừa và thói quen nhỏ",
 "Tuần này bạn đã chăm sóc tinh thần mình bằng cách nào?",None,None,None,None,
 "chọn 1 việc: đi bộ thêm 1.000 bước/ngày, hoặc dọn tủ thuốc gia đình cuối tuần này.",
 "Chăm sóc tinh thần và phòng ngừa là nền tảng của sống khỏe.",
 "Tổng hợp các bài ngày 22–28","#NhinLaiTuan4",
 R=["Kiệt sức là hiện tượng nghề nghiệp (WHO)","Lo âu kéo dài có thể điều trị","Buồn chán trên 2 tuần: tìm hỗ trợ","Căng thẳng ảnh hưởng nhiều cơ quan","Chải răng 2 phút, 2 lần/ngày","Chảy máu chân răng: khám nha","Chống nắng mỗi ngày","Nốt ruồi: quy tắc ABCDE","Tiêm nhắc uốn ván mỗi 10 năm","Đứng dậy mỗi 30–60 phút, hướng tới 7.000 bước"])

a(29,1,L5,"heart","5 dấu hiệu cần gọi cấp cứu ngay – đừng chờ",
 "Có những lúc \"để mai đi khám\" là quá muộn.",
 ["Không biết khi nào cần gọi cấp cứu","Ngại làm phiền, sợ tốn kém","Tự chịu đựng ở nhà"],
 "đợi xem triệu chứng có tự hết không.",
 ["Các dấu hiệu cần cấp cứu ngay gồm: đau tức ngực, khó thở nặng, yếu liệt hoặc méo miệng, nói khó đột ngột, đau đầu dữ dội đột ngột, lú lẫn hoặc ngất.",
  "Trong đột quỵ và nhồi máu cơ tim, mỗi phút đều quan trọng – điều trị sớm giúp giảm tổn thương."],
 ["Lưu số cấp cứu 115 trong điện thoại","Chia sẻ các dấu hiệu này với cả gia đình","Ghi sẵn danh sách thuốc, bệnh của người lớn tuổi trong nhà"],
 "khi nghi ngờ, gọi cấp cứu 115 ngay – không tự lái xe khi đang có triệu chứng.",
 "Đau ngực, khó thở, yếu liệt, nói khó, đau đầu dữ dội đột ngột: gọi 115.",
 "American Heart Association; NHS – When to call 999","#DauHieuCapCuu")

a(29,2,L5,"eye","Nhật ký sức khỏe: công cụ đơn giản giúp bác sĩ hiểu bạn",
 "Đến phòng khám, bác sĩ hỏi \"đau từ bao giờ\" – bạn có nhớ chính xác?",
 ["Quên triệu chứng khi gặp bác sĩ","Không nhớ tên thuốc đang dùng","Mỗi lần khám một nơi, không có hồ sơ"],
 "kể theo trí nhớ, thiếu thông tin.",
 ["Ghi chép triệu chứng (thời điểm, mức độ, yếu tố làm nặng hơn), thuốc đang dùng và kết quả xét nghiệm giúp buổi khám hiệu quả hơn.",
  "Danh sách câu hỏi chuẩn bị trước giúp bạn không quên điều muốn hỏi."],
 ["Ghi chép trên điện thoại hoặc sổ nhỏ","Chụp ảnh nhãn thuốc, kết quả xét nghiệm","Viết sẵn 3 câu hỏi trước mỗi lần khám"],
 "mang theo nhật ký và kết quả cũ mỗi lần đi khám.",
 "Ghi triệu chứng, thuốc, kết quả xét nghiệm giúp buổi khám hiệu quả hơn.",
 "NIA – Talking With Your Doctor","#NhatKySucKhoe")

a(30,1,L5,"shield","Checklist 10 thói quen chủ động sức khỏe – bạn đạt mấy điểm?",
 "Tự chấm điểm: bạn đang làm được bao nhiêu điều trong 10 thói quen này?",
 ["Không biết bắt đầu từ đâu","Thay đổi nhiều thứ rồi bỏ cuộc","Cần một danh sách đơn giản"],
 "đợi có bệnh mới thay đổi.",
 ["Phòng bệnh hiệu quả thường đến từ những thói quen nhỏ, đều đặn.",
  "10 thói quen: ngủ đủ và đều giờ, đứng dậy mỗi giờ, đi bộ hướng tới 7.000 bước, đo huyết áp, xét nghiệm định kỳ, tầm soát theo tuổi, chải răng đúng cách, chống nắng, tiêm phòng, chăm sóc tinh thần."],
 ["Chấm điểm 10 thói quen trên","Chọn 1 thói quen bắt đầu tuần này","Duy trì 3–4 tuần rồi thêm thói quen tiếp theo"],
 "bắt đầu nhỏ, giữ đều – và đi khám khi có dấu hiệu bất thường.",
 "10 thói quen nhỏ, mỗi lần thêm một – chủ động sức khỏe lâu dài.",
 "Tổng hợp từ WHO, NHS, AHA, USPSTF","#Checklist10ThoiQuen")

a(30,2,LR,"heart","Khép lại 30 ngày: hiểu cơ thể để chủ động sức khỏe",
 "30 ngày – bạn đã lắng nghe cơ thể mình nhiều hơn chưa?",None,None,None,None,
 "tháng sau trang sẽ đi sâu vào từng nhóm: sức khỏe phụ nữ tuổi 40, tim mạch, giấc ngủ – theo dõi trang để không bỏ lỡ nhé.",
 "Hiểu cơ thể, biết khi nào tự chăm sóc và khi nào cần đi khám.",
 "Tổng hợp chuỗi 30 ngày Sống Khỏe Bốn Phương","#SongKhoe30Ngay",
 R=["Tuần 1 – Những cơn đau quen thuộc, mất ngủ, tiêu hóa","Tuần 2 – Huyết áp, đường huyết, mỡ máu, tuyến giáp","Tuần 3 – Tầm soát phụ nữ, xương khớp, tai mũi họng","Tuần 4 – Tinh thần, răng miệng, da, tiêm phòng, vận động","Điều quan trọng nhất: chủ động theo dõi và đi khám đúng lúc"])

if __name__=="__main__":
    from datetime import date
    out=build("SK",date(2026,12,3),X,"🌿 SỐNG KHỎE BỐN PHƯƠNG",
      "💚 Theo dõi trang Sống Khỏe Bốn Phương để hiểu cơ thể và chủ động chăm sóc sức khỏe mỗi ngày. Lưu bài lại để áp dụng, và bình luận kể vấn đề sức khỏe bạn đang quan tâm nhé!",
      "Bài viết chia sẻ kiến thức tham khảo, không thay thế chẩn đoán và điều trị của bác sĩ.",
      ["#SongKhoeBonPhuong","#ChuDongSucKhoe"],"sk.json")
    import re,collections
    c=collections.Counter((p['d'],p['id'][-4:]) for p in out)
    print(len(out),[k for k,v in c.items() if v>1])
    for p in out:
        m=[x.group(0) for x in re.finditer(BAD,p['caption'])]
        if m: print('BAD',p['id'],m)
