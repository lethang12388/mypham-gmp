from common import *
X=[]
def a(d,s,lab,ic,T,H,P,U,S,A,K,F,src,tag,W=None,R=None):
    X.append(dict(d=d,s=s,lab=lab,ic=ic,T=T,H=H,P=P,U=U,S=S,A=A,K=K,F=F,src=src,tag=tag,W=W,R=R))
L1,L2,L3,L4,L5,LR="HIỂU SỢI TÓC","HIỂU DA ĐẦU","ĐỌC NHÃN DẦU GỘI","DÂN GIAN & KHOA HỌC","PHỤC HỒI TÓC","NHÌN LẠI TUẦN"
AAD="Viện Da liễu Hoa Kỳ (AAD)"

# ===== TUẦN 1: HIỂU SỢI TÓC =====
a(1,1,L1,"hair","Sợi tóc có 3 lớp – lớp ngoài cùng là vảy keratin xếp như mái ngói",
 "Bạn có biết vì sao có hôm tóc bóng mượt, có hôm lại xơ rối dù dùng cùng một loại dầu gội?",
 ["Tóc lúc mượt lúc xơ, khó đoán","Chải là rối, ngọn tóc ráp tay","Đổi dầu gội liên tục mà không thấy khác"],
 "đổi sang dầu gội \"siêu mượt\" mới, nhưng không biết sợi tóc mình đang thiếu gì.",
 ["Mỗi sợi tóc có 3 lớp: lớp biểu bì (cuticle) ngoài cùng gồm nhiều lớp vảy keratin xếp chồng như mái ngói; lớp vỏ (cortex) ở giữa chứa sắc tố và quyết định độ chắc; lớp tủy (medulla) trong cùng, có khi không có ở tóc mảnh.",
  "Khi các vảy nằm khép, ánh sáng phản chiếu đều nên tóc bóng. Khi vảy bị nhiệt, hóa chất, chà xát làm bong, mở, tóc xỉn, xơ và dễ rối."],
 ["Gội bằng nước ấm vừa, không quá nóng","Lau tóc bằng cách thấm nhẹ, không vò mạnh","Luôn dùng dầu xả ở phần thân và ngọn tóc"],
 "chăm sóc nhẹ nhàng để giữ lớp biểu bì nguyên vẹn – vì lớp vảy đã bong thì không tự lành lại được.",
 "Lớp vảy keratin bong ra thì không tự lành lại – nên phòng hư tổn quan trọng hơn chữa.",
 f"{AAD}; tài liệu cấu trúc sợi tóc trong khoa học tóc","#CauTrucSoiToc")

a(1,2,L1,"follicle","Phần tóc bạn nhìn thấy là \"tế bào đã sừng hóa\" – sự sống nằm ở nang tóc",
 "Vì sao bôi dưỡng bên ngoài chỉ giúp tóc đẹp hơn, còn tóc mọc khỏe phải bắt đầu từ chân tóc?",
 ["Dùng nhiều sản phẩm dưỡng mà tóc mới mọc vẫn mảnh","Nghĩ thuốc bôi lên ngọn sẽ làm tóc \"sống lại\"","Ít quan tâm da đầu, chỉ chăm phần ngọn"],
 "mua thêm serum, mặt nạ cho ngọn tóc và hy vọng tóc mọc dày hơn.",
 ["Tóc được tạo ra trong nang tóc dưới da đầu, nơi có mạch máu nuôi dưỡng. Khi đẩy lên khỏi da đầu, tế bào đã sừng hóa thành keratin – giống như móng tay.",
  "Vì vậy sản phẩm bôi lên thân tóc chủ yếu giúp bảo vệ, làm mượt, giảm gãy. Độ dày, tốc độ mọc phụ thuộc nang tóc: di truyền, nội tiết, dinh dưỡng, sức khỏe da đầu."],
 ["Chăm da đầu sạch, thoáng như chăm da mặt","Ăn đủ đạm, rau, trái cây mỗi ngày","Ngủ đủ và giảm căng thẳng kéo dài"],
 "chăm cả hai đầu: da đầu khỏe từ bên trong và lớp tóc được bảo vệ bên ngoài.",
 "Tóc mọc ra từ nang tóc dưới da đầu – chăm da đầu là chăm \"gốc\" của sợi tóc.",
 f"{AAD} – Hair loss: Who gets and causes","#NangToc")

a(2,1,L1,"scale","Tóc mảnh, tóc dày, tóc thưa – ba khái niệm khác nhau",
 "Tóc bạn mảnh hay thưa? Nhầm hai điều này dễ chọn sai cách chăm.",
 ["Nhìn tóc ít nhưng không biết do sợi nhỏ hay do rụng","Buộc tóc thấy đuôi tóc nhỏ dần qua năm tháng","Dùng sản phẩm \"làm dày\" mà không rõ cho loại tóc nào"],
 "mua sản phẩm theo quảng cáo \"tóc dày gấp đôi\" mà chưa biết tóc mình thuộc loại nào.",
 ["Độ mảnh/dày nói về đường kính từng sợi tóc. Độ thưa/rậm nói về mật độ – có bao nhiêu sợi trên một vùng da đầu.",
  "Có người sợi to nhưng mật độ thưa, có người sợi mảnh nhưng mọc dày. Tóc thưa dần, lộ da đầu vùng đỉnh có thể là dấu hiệu rụng tóc cần bác sĩ da liễu đánh giá."],
 ["Lấy 1 sợi tóc rụng, so với sợi chỉ may: mảnh hơn là tóc mảnh","Rẽ ngôi giữa, chụp ảnh đỉnh đầu mỗi tháng để so sánh","Tóc mảnh: chọn sản phẩm nhẹ, tránh dầu nặng bết tóc"],
 "nếu đường rẽ ngôi rộng dần hoặc tóc rụng thành mảng, nên đi khám da liễu sớm – điều trị sớm cho kết quả tốt hơn.",
 "Mảnh là đường kính sợi, thưa là mật độ – hai vấn đề, hai cách chăm khác nhau.",
 f"{AAD} – Hair loss in women","#LoaiToc")

a(2,2,L1,"flask","Độ xốp của tóc – vì sao tóc bạn hút dầu xả hay \"trơ\" với dưỡng",
 "Cùng một loại dầu ủ, sao tóc người này mềm, tóc người kia vẫn khô?",
 ["Bôi dầu xả xong tóc vẫn khô ráp","Hoặc ngược lại: dưỡng một chút là tóc bết","Tóc nhuộm, tẩy nhiều lần khô nhanh sau khi gội"],
 "tăng lượng dầu ủ, để lâu hơn, mà kết quả vẫn không như ý.",
 ["Độ xốp (porosity) là khả năng tóc hút và giữ nước. Tóc khỏe có vảy khép, hút nước chậm. Tóc đã hư tổn do tẩy, nhuộm, nhiệt có vảy hở, hút nước nhanh nhưng cũng mất nước nhanh.",
  "Mẹo thả sợi tóc vào cốc nước chỉ mang tính tham khảo, vì dầu trên tóc làm sai kết quả. Cách quan sát thực tế hơn: tóc khô nhanh hay chậm sau khi gội."],
 ["Tóc khô rất nhanh sau gội: ưu tiên dầu xả, dầu dưỡng khóa ẩm","Tóc lâu khô, dễ bết: dùng sản phẩm nhẹ, lượng ít","Ghi lại 2 tuần cảm nhận tóc để chọn đúng sản phẩm"],
 "chăm tóc theo tình trạng thực tế của sợi tóc, không theo tên gọi trên bao bì.",
 "Tóc đã tẩy, nhuộm thường xốp hơn: hút nước nhanh, khô cũng nhanh.",
 "Tài liệu khoa học tóc về độ xốp và hư tổn lớp biểu bì","#DoXopCuaToc")

a(3,1,L1,"dna","Màu tóc do 2 loại sắc tố melanin quyết định",
 "Vì sao tóc người Việt đen, tóc người Bắc Âu lại vàng – và vì sao tóc bạn có ánh nâu đỏ?",
 ["Tóc ngả nâu, khô khi đi nắng nhiều","Thắc mắc vì sao tóc mình không đen tuyền","Muốn biết nhuộm tác động gì lên màu tóc thật"],
 "nhuộm phủ màu ngay khi thấy tóc ngả màu, chưa hiểu nguyên nhân.",
 ["Tế bào sắc tố ở nang tóc tạo 2 loại melanin: eumelanin (nâu – đen) và pheomelanin (vàng – đỏ). Tỷ lệ và lượng melanin do di truyền quyết định màu tóc.",
  "Người Đông Á có nhiều eumelanin nên tóc đen. Nắng (tia UV) có thể làm phân hủy sắc tố, khiến tóc ngả nâu và khô – giống như da bị cháy nắng."],
 ["Đội nón rộng vành khi đi nắng lâu","Hạn chế tẩy tóc liên tục – tẩy phá melanin trong sợi tóc","Chọn màu nhuộm gần màu tự nhiên để giãn lịch nhuộm lại"],
 "bảo vệ tóc khỏi nắng như bảo vệ da, đặc biệt tóc đã nhuộm.",
 "Màu tóc = tỷ lệ eumelanin (nâu đen) và pheomelanin (vàng đỏ) trong sợi tóc.",
 f"{AAD}; tài liệu sinh học sắc tố tóc","#MauToc")

a(3,2,L1,"clock","Tóc bạc sớm: di truyền là chính, nhưng không phải tất cả",
 "Mới ngoài 30 đã lấm tấm tóc bạc – do tuổi, do gen hay do căng thẳng?",
 ["Thấy sợi bạc ở thái dương, đỉnh đầu","Nghe nói nhổ một sợi mọc ra ba sợi","Lo lắng, tìm đủ cách \"đen tóc\""],
 "nhổ tóc bạc, hoặc dùng các bài thuốc truyền miệng chưa rõ nguồn gốc.",
 ["Tóc bạc khi tế bào sắc tố ở nang tóc giảm hoặc ngừng hoạt động. Thời điểm bạc chủ yếu do di truyền.",
  "Năm 2020, nhóm nghiên cứu Đại học Harvard (đăng trên Nature) cho thấy ở chuột, căng thẳng cấp tính có thể làm cạn tế bào gốc sắc tố. Ở người còn cần thêm nghiên cứu. Nhổ tóc bạc không làm mọc thêm tóc bạc, nhưng nhổ nhiều có thể làm tổn thương nang tóc."],
 ["Không nhổ – cắt sát nếu muốn","Ngủ đủ, quản lý căng thẳng","Tóc bạc kèm mệt mỏi, sụt cân bất thường: đi khám để kiểm tra tuyến giáp, thiếu vitamin B12"],
 "chấp nhận tóc bạc do tuổi, và đi khám nếu tóc bạc đi kèm các dấu hiệu sức khỏe khác.",
 "Nhổ tóc bạc không làm mọc thêm tóc bạc – nhưng có thể làm tổn thương nang tóc.",
 f"Zhang và cộng sự, Nature (2020); {AAD}","#TocBacSom")

a(4,1,L1,"shield","Tóc người châu Á, châu Phi, châu Âu khác nhau thế nào?",
 "Vì sao tóc châu Phi xoăn tít, tóc châu Á thẳng và cứng – cách chăm có giống nhau không?",
 ["Bắt chước mẹo chăm tóc của người phương Tây trên mạng","Thấy không hợp nhưng không hiểu vì sao","Không biết tóc mình mạnh – yếu ở điểm nào"],
 "áp dụng nguyên xi công thức dưỡng tóc của người có kiểu tóc khác hẳn mình.",
 ["Các nghiên cứu khoa học tóc mô tả: tóc người Đông Á thường thẳng, mặt cắt tròn, đường kính lớn. Tóc người gốc Phi thường xoăn, mặt cắt dẹt hình elip, dễ gãy ở các khúc cong. Tóc người châu Âu đa dạng về độ xoăn và màu.",
  "Tóc xoăn khó đưa dầu tự nhiên từ da đầu xuống ngọn nên dễ khô hơn. Tóc thẳng, sợi to như tóc người Việt thường chắc nhưng da đầu có thể nhanh bết dầu."],
 ["Tóc thẳng, da đầu nhanh dầu: gội đều, dầu xả chỉ ở ngọn","Tóc xoăn, khô: giảm số lần gội, tăng dưỡng ẩm","Chọn mẹo chăm tóc của người có kiểu tóc giống mình"],
 "chăm tóc theo đặc điểm sợi tóc và da đầu của chính mình.",
 "Tóc người Đông Á thường thẳng, sợi tròn và to; tóc gốc Phi xoăn, sợi dẹt, dễ gãy.",
 "Tài liệu khoa học tóc về đặc điểm tóc theo nhóm dân tộc","#TocChauA")

a(4,2,L1,"sun","Tóc người Việt: chắc khỏe nhưng chịu nắng nóng, khói bụi và mồ hôi",
 "Khí hậu nóng ẩm, đội mũ bảo hiểm mỗi ngày – tóc và da đầu người Việt chịu những gì?",
 ["Da đầu bết dầu, ngứa sau một ngày đội mũ","Tóc ngả màu, khô vì nắng","Hay gội đầu bằng nước rất nóng hoặc gội mỗi ngày bằng dầu gội mạnh"],
 "gội thật nhiều, thật mạnh tay để \"sạch dầu\", rồi tóc càng khô.",
 ["Thời tiết nóng ẩm làm tuyến mồ hôi và tuyến bã hoạt động nhiều; mũ bảo hiểm giữ nhiệt và ẩm trên da đầu.",
  "Gội quá mạnh tay, nước quá nóng có thể làm khô da đầu, khiến da đầu càng tiết dầu bù lại và dễ ngứa."],
 ["Dùng khăn lót mũ bảo hiểm, giặt định kỳ","Gội bằng nước ấm, massage bằng đầu ngón tay, không cào móng","Che tóc khi đi nắng lâu"],
 "giữ da đầu sạch – thoáng – khô, và nhẹ tay khi gội.",
 "Gội quá mạnh tay và nước quá nóng có thể khiến da đầu khô, ngứa hơn.",
 f"{AAD} – Tips for healthy hair","#TocNguoiViet")

a(5,1,L1,"clock","Chu kỳ sống của một sợi tóc: mọc – nghỉ – rụng",
 "Mỗi ngày rụng tóc trong lược – bao nhiêu sợi là bình thường?",
 ["Thấy tóc rụng khi chải, khi gội là hoảng","Đếm tóc rụng mỗi ngày","Mua đủ loại sản phẩm chống rụng"],
 "lo lắng và dùng sản phẩm chống rụng ngay khi thấy vài sợi trong lược.",
 ["Mỗi sợi tóc trải qua 3 giai đoạn: mọc (anagen) kéo dài vài năm; chuyển tiếp (catagen) vài tuần; nghỉ (telogen) khoảng vài tháng rồi rụng để sợi mới mọc lên.",
  "Theo Viện Da liễu Hoa Kỳ, rụng khoảng 50–100 sợi mỗi ngày là bình thường. Ngày gội, số tóc rụng có thể nhiều hơn vì gom cả tóc đã rụng từ hôm trước."],
 ["Theo dõi xu hướng trong vài tuần thay vì đếm từng ngày","Chải nhẹ từ ngọn lên gốc để giảm gãy","Thấy tóc rụng thành mảng, lộ da đầu: đi khám"],
 "rụng tóc nhiều bất thường kéo dài hơn vài tuần nên được bác sĩ da liễu tìm nguyên nhân.",
 "Rụng khoảng 50–100 sợi tóc mỗi ngày là bình thường.",
 f"{AAD} – Do you have hair loss or hair shedding?","#ChuKyToc")

a(5,2,L1,"moon","Rụng tóc sau sinh, sau ốm, sau biến cố: vì sao 2–3 tháng sau mới rụng?",
 "Sinh con xong vài tháng, tóc rụng từng nắm – có phải bị hói không?",
 ["Rụng tóc nhiều sau sinh, sau sốt cao, sau phẫu thuật","Rụng tóc sau một giai đoạn căng thẳng, ăn kiêng mạnh","Không hiểu vì sao giờ mới rụng"],
 "hoảng sợ và tìm thuốc mọc tóc ngay.",
 ["Viện Da liễu Hoa Kỳ gọi đây là \"rụng tóc dạng telogen\" (telogen effluvium): sau một cú sốc với cơ thể như sinh con, sốt cao, giảm cân nhanh, căng thẳng lớn, nhiều sợi tóc cùng chuyển sang giai đoạn nghỉ, rồi rụng khoảng 2–3 tháng sau.",
  "Thường tóc sẽ mọc lại khi nguyên nhân qua đi, có thể mất 6–9 tháng để tóc trở về như cũ."],
 ["Ăn đủ đạm, sắt, rau trái cây; không ăn kiêng cực đoan","Nhẹ tay khi gội, chải; tránh buộc chặt","Ghi lại thời điểm bắt đầu rụng để kể với bác sĩ"],
 "nếu rụng kéo dài quá 6 tháng hoặc kèm mệt, da xanh, nên khám để kiểm tra thiếu sắt, tuyến giáp.",
 "Rụng tóc sau sinh, sau ốm thường xảy ra 2–3 tháng sau biến cố và đa số sẽ mọc lại.",
 f"{AAD} – Hair shedding","#RungTocSauSinh")

a(6,1,L1,"clock","Tóc mọc bao nhiêu mỗi tháng – và cắt tóc có làm tóc mọc nhanh hơn?",
 "Cắt tóc thường xuyên thì tóc mọc nhanh và dày hơn – đúng hay sai?",
 ["Muốn nuôi tóc dài nhanh","Nghe khuyên cắt thường xuyên để tóc mọc nhanh","Thấy tóc mãi không dài thêm"],
 "cắt tóc liên tục với hy vọng tóc mọc nhanh hơn.",
 ["Tóc mọc ra từ nang tóc dưới da đầu, nên cắt phần ngọn không ảnh hưởng tốc độ mọc. Theo Viện Da liễu Hoa Kỳ, tóc mọc khoảng 15 cm mỗi năm (hơn 1 cm mỗi tháng).",
  "Cắt tỉa giúp bỏ phần ngọn chẻ, khiến tóc trông dày và đều hơn. Tóc \"mãi không dài\" thường do gãy ở ngọn nhanh bằng tốc độ mọc."],
 ["Tỉa ngọn chẻ mỗi 2–3 tháng","Giảm nhiệt và ma sát để tóc ít gãy","Kiên nhẫn: muốn tóc dài thêm 10 cm cần gần 1 năm"],
 "muốn tóc dài, hãy giữ cho phần ngọn ít gãy, không phải cắt nhiều hơn.",
 "Tóc mọc khoảng 15 cm mỗi năm; cắt tóc không làm tóc mọc nhanh hơn.",
 f"{AAD} – Hair care myths","#NuoiTocDai")

a(6,2,L1,"bowl","Tóc được nuôi từ bữa ăn: đạm, sắt, kẽm – và sự thật về biotin",
 "Uống biotin cho tóc mọc nhanh – có thật sự cần không?",
 ["Ăn kiêng, bỏ bữa, tóc rụng và mảnh","Thấy quảng cáo biotin liều cao cho tóc","Uống nhiều loại viên bổ sung cùng lúc"],
 "tự mua viên uống \"mọc tóc\" liều cao mà không biết cơ thể có thiếu hay không.",
 ["Sợi tóc chủ yếu là protein keratin. Thiếu đạm, thiếu sắt, giảm cân quá nhanh có thể khiến tóc rụng nhiều.",
  "Theo Viện Da liễu Hoa Kỳ, thiếu biotin rất hiếm; bổ sung biotin khi không thiếu chưa chứng minh giúp tóc mọc. Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) cảnh báo biotin liều cao có thể làm sai lệch một số kết quả xét nghiệm máu."],
 ["Mỗi bữa có nguồn đạm: cá, trứng, thịt, đậu","Ăn rau xanh đậm, thịt đỏ vừa phải để có sắt","Đi xét nghiệm nếu nghi thiếu chất, thay vì tự uống"],
 "ăn đủ và đa dạng trước; chỉ bổ sung khi bác sĩ xác định thiếu. Nhớ báo bác sĩ nếu đang uống biotin trước khi xét nghiệm máu.",
 "Bổ sung biotin khi không thiếu chưa được chứng minh giúp tóc mọc.",
 f"{AAD}; FDA – cảnh báo biotin và xét nghiệm (2017, cập nhật 2019)","#DinhDuongChoToc")

a(7,1,L1,"follicle","Sau 35 tuổi: tóc mảnh dần, thưa vùng đỉnh – nhận biết sớm",
 "Đường rẽ ngôi ngày càng rộng, buộc tóc nhỏ hơn trước – chuyện bình thường của tuổi?",
 ["Đường ngôi giữa rộng dần","Đỉnh đầu lộ da khi đứng dưới đèn","Tóc mới mọc mảnh, ngắn hơn trước"],
 "đổi kiểu tóc che đi, hoặc dùng mẹo dân gian kéo dài nhiều tháng.",
 ["Rụng tóc kiểu nữ (female pattern hair loss) là dạng rụng tóc thường gặp nhất ở phụ nữ, theo Viện Da liễu Hoa Kỳ. Tóc thưa dần ở đỉnh, đường ngôi rộng ra, thường không hói hẳn.",
  "Nguyên nhân liên quan di truyền và nội tiết, hay rõ hơn quanh tuổi mãn kinh. Phát hiện sớm giúp điều trị hiệu quả hơn; có những phương pháp đã được chứng minh do bác sĩ chỉ định."],
 ["Chụp ảnh đường ngôi mỗi tháng cùng ánh sáng để so sánh","Tránh buộc chặt, uốn duỗi liên tục","Ghi lại tiền sử gia đình để kể với bác sĩ"],
 "khám da liễu sớm khi thấy tóc thưa dần – đừng tự kéo dài nhiều tháng với mẹo chưa kiểm chứng.",
 "Rụng tóc kiểu nữ là dạng rụng tóc thường gặp nhất ở phụ nữ – phát hiện sớm, điều trị tốt hơn.",
 f"{AAD} – Female pattern hair loss","#TocThuaSau35")

a(7,2,LR,"leaf","Nhìn lại tuần 1: hiểu sợi tóc trước khi chọn cách chăm",
 "Tuần đầu tiên – bạn đã hiểu tóc mình hơn chưa?",None,None,None,None,
 "chọn 1 thói quen nhẹ nhàng nhất (lau tóc bằng cách thấm, không vò) và giữ suốt tuần tới.",
 "Hiểu sợi tóc là bước đầu tiên của chăm tóc đúng cách.",
 "Tổng hợp các bài ngày 1–7","#NhinLaiTuan1",
 R=["Sợi tóc có 3 lớp, lớp vảy keratin ngoài cùng bong thì không tự lành","Tóc mọc từ nang tóc – chăm da đầu là chăm gốc","Mảnh là đường kính, thưa là mật độ","Màu tóc do eumelanin và pheomelanin","Rụng 50–100 sợi/ngày là bình thường","Tóc mọc khoảng 15 cm/năm, cắt tóc không làm mọc nhanh hơn","Ăn đủ đạm, sắt trước khi nghĩ đến viên bổ sung","Tóc thưa dần vùng đỉnh: khám da liễu sớm"])

# ===== TUẦN 2: HIỂU DA ĐẦU =====
a(8,1,L2,"follicle","Da đầu khỏe có tính axit nhẹ – điều ít người để ý",
 "Gội xong tóc rít, da đầu căng khô – có thể do độ pH của thứ bạn đang dùng?",
 ["Gội bằng xà phòng tắm hoặc nước rửa chén pha loãng","Tóc rít, rối sau gội","Da đầu căng, ngứa"],
 "chọn dầu gội theo mùi thơm và độ nhiều bọt.",
 ["Bề mặt da, kể cả da đầu, có tính axit nhẹ (pH khoảng 4,5–5,5) – lớp \"màng axit\" giúp bảo vệ da.",
  "Nghiên cứu tổng quan của Gavazzoni Dias và cộng sự (2014) cho thấy dầu gội có pH kiềm (trên 5,5) có thể làm tăng điện tích âm và ma sát giữa các sợi tóc, khiến tóc xơ rối hơn."],
 ["Không gội đầu bằng xà phòng tắm hay xà bông rửa chén","Ưu tiên dầu gội ghi rõ độ pH hơi axit hoặc dịu nhẹ","Luôn dùng dầu xả để khép lớp vảy tóc"],
 "chọn sản phẩm làm sạch dịu nhẹ, phù hợp độ pH tự nhiên của da đầu.",
 "Da đầu có tính axit nhẹ; dầu gội quá kiềm có thể làm tóc xơ rối hơn.",
 "Gavazzoni Dias và cộng sự, International Journal of Trichology (2014)","#PHDaDau")

a(8,2,L2,"drop","Bã nhờn: \"kem dưỡng tự nhiên\" của tóc, không phải kẻ thù",
 "Da đầu bết dầu sau một ngày – nên gội sạch hết dầu hay giữ lại một phần?",
 ["Da đầu bết sau 1 ngày, ngọn tóc lại khô","Gội 2 lần/ngày cho sạch dầu","Dùng phấn, dầu gội khô liên tục"],
 "gội thật nhiều, tẩy dầu thật mạnh.",
 ["Tuyến bã nhờn ở nang tóc tiết ra chất dầu giúp bảo vệ da đầu và làm mềm sợi tóc. Lượng dầu chịu ảnh hưởng của di truyền, nội tiết, thời tiết.",
  "Gội quá mạnh làm mất lớp dầu bảo vệ, có thể khiến da đầu khô, kích ứng. Ngọn tóc dài thường khô vì dầu không xuống tới."],
 ["Tập trung dầu gội ở da đầu, để bọt chảy qua thân tóc","Dùng dầu xả ở ngọn, tránh chân tóc nếu da đầu dầu","Hạn chế sờ tay lên tóc liên tục trong ngày"],
 "Viện Da liễu Hoa Kỳ khuyên tập trung dầu gội ở da đầu, dầu xả ở ngọn tóc.",
 "Gội dầu gội ở da đầu, dầu xả ở ngọn – đơn giản mà đúng.",
 f"{AAD} – Tips for healthy hair","#DaDauDau")

a(9,1,L2,"follicle","Gàu đến từ đâu? Nấm men Malassezia và bã nhờn",
 "Gội ngày nào cũng có gàu – vì sao gội nhiều vẫn không hết?",
 ["Vảy trắng trên vai áo","Ngứa da đầu, nhất là khi nóng","Gội nhiều vẫn thấy gàu"],
 "gội thật nhiều lần bằng dầu gội thường, cào gãi mạnh.",
 ["Gàu liên quan đến nấm men Malassezia sống tự nhiên trên da đầu, \"ăn\" bã nhờn và gây phản ứng ở người nhạy cảm – da đầu bong vảy và ngứa.",
  "Theo Viện Da liễu Hoa Kỳ, dầu gội trị gàu chứa các hoạt chất như kẽm pyrithione, selenium sulfide, ketoconazole, axit salicylic hoặc nhựa than đá – mỗi loại tác động theo cách khác nhau."],
 ["Đọc thành phần để chọn dầu gội có hoạt chất trị gàu","Để bọt trên da đầu khoảng 5 phút rồi mới xả (theo AAD)","Nếu một loại không hiệu quả sau vài tuần, thử loại có hoạt chất khác"],
 "gàu kéo dài, da đầu đỏ, đóng vảy dày nên đi khám để phân biệt với viêm da tiết bã, vảy nến.",
 "Dầu gội trị gàu nên để bọt trên da đầu khoảng 5 phút rồi mới xả.",
 f"{AAD} – How to treat dandruff","#Gau")

a(9,2,L2,"moon","Gội xong đi ngủ khi tóc còn ướt – thói quen dễ gây ngứa và gàu",
 "Tối gội đầu, lau sơ rồi lên giường – da đầu bạn ẩm suốt bao nhiêu tiếng?",
 ["Gội tối muộn, mệt nên không sấy","Sáng dậy tóc rối, da đầu có mùi","Hay ngứa, có gàu dù gội thường xuyên"],
 "chỉ lau ráo bằng khăn rồi đi ngủ.",
 ["Da đầu ẩm và ấm kéo dài dưới gối là môi trường thuận lợi cho nấm men trên da đầu phát triển.",
  "Tóc ướt cũng yếu hơn tóc khô, dễ giãn và gãy khi cọ xát với gối suốt đêm."],
 ["Gội sớm hơn, trước giờ ngủ ít nhất 1–2 tiếng","Sấy khô da đầu trước, sấy ở chế độ ấm","Giặt vỏ gối thường xuyên"],
 "đảm bảo da đầu khô hoàn toàn trước khi ngủ.",
 "Da đầu ẩm kéo dài dưới gối dễ tạo điều kiện cho nấm men phát triển.",
 f"{AAD}; tài liệu khoa học tóc về độ bền tóc khi ướt","#KhongNguKhiTocUot")

a(10,1,L2,"sun","Sấy tóc có hại hơn để khô tự nhiên? Nghiên cứu nói điều bất ngờ",
 "Sợ sấy làm hư tóc nên để khô tự nhiên – đúng hay chưa đủ?",
 ["Không bao giờ sấy vì sợ hư tóc","Để tóc ướt hàng giờ","Hoặc sấy nóng sát đầu cho nhanh"],
 "chọn một trong hai thái cực: không sấy hoặc sấy thật nóng.",
 ["Nghiên cứu của Lee và cộng sự (Annals of Dermatology, 2011) so sánh nhiều cách làm khô: để tóc ướt lâu cũng gây tổn thương một phần cấu trúc bên trong sợi tóc; sấy ở khoảng cách khoảng 15 cm và di chuyển liên tục ít gây hại hơn sấy nóng sát.",
  "Điểm mấu chốt: tránh nhiệt quá cao và tránh để tóc ướt quá lâu."],
 ["Thấm khô bằng khăn mềm trước","Sấy cách tóc khoảng 15 cm, di chuyển máy liên tục","Dùng chế độ ấm, sấy da đầu trước, ngọn sau"],
 "sấy đúng cách ở nhiệt độ vừa phải tốt hơn để tóc ướt quá lâu.",
 "Sấy cách 15 cm, di chuyển liên tục ít hại hơn sấy nóng sát đầu.",
 "Lee và cộng sự, Annals of Dermatology (2011)","#SayTocDungCach")

a(10,2,L2,"water","Bao lâu nên gội đầu một lần?",
 "Gội mỗi ngày hay 2–3 ngày một lần mới đúng?",
 ["Gội mỗi ngày nhưng tóc khô xơ","Hoặc để lâu vì sợ rụng tóc khi gội","Da đầu ngứa khi để lâu không gội"],
 "theo lời khuyên chung chung, không theo tình trạng da đầu mình.",
 ["Theo Viện Da liễu Hoa Kỳ, tần suất gội tùy thuộc lượng dầu trên da đầu: da đầu nhiều dầu có thể gội thường xuyên hơn; tóc khô, tóc đã xử lý hóa chất hoặc người lớn tuổi có thể gội thưa hơn.",
  "Tóc rụng khi gội phần lớn là những sợi đã ở giai đoạn rụng – gội thưa không giữ được chúng."],
 ["Da đầu dầu, đổ mồ hôi nhiều: gội hằng ngày hoặc cách ngày","Tóc khô, đã nhuộm uốn: 2–3 lần/tuần","Quan sát: gội khi da đầu bắt đầu bết, ngứa"],
 "gội theo nhu cầu của da đầu bạn, không có một con số chung cho mọi người.",
 "Tần suất gội tùy lượng dầu trên da đầu – không có con số chung cho mọi người.",
 f"{AAD} – Tips for healthy hair","#GoiDauBaoLau")

a(11,1,L2,"bottle","Gội đầu đúng cách – 5 bước tưởng ai cũng biết",
 "Bạn có đang gội đầu sai cách mỗi ngày mà không biết?",
 ["Đổ dầu gội trực tiếp lên đỉnh đầu","Cào da đầu bằng móng tay","Xả vội, còn bọt ở gáy, sau tai"],
 "gội nhanh, mạnh tay cho xong.",
 ["Móng tay cào có thể làm trầy xước da đầu, dễ kích ứng.",
  "Cặn dầu gội, dầu xả còn sót lại có thể gây ngứa, bết."],
 ["Làm ướt tóc kỹ bằng nước ấm, tạo bọt dầu gội trong lòng bàn tay trước","Massage da đầu bằng đầu ngón tay 1–2 phút, để bọt chảy qua thân tóc","Xả thật sạch, đặc biệt vùng gáy, sau tai, rồi dùng dầu xả ở ngọn"],
 "gội nhẹ nhàng, xả kỹ, dầu xả ở phần ngọn.",
 "Massage da đầu bằng đầu ngón tay, không dùng móng.",
 f"{AAD} – Tips for healthy hair","#GoiDauDungCach")

a(11,2,L2,"shield","Ngứa da đầu kéo dài: không chỉ là gàu",
 "Ngứa, đỏ, đóng vảy dày ở chân tóc – khi nào là dấu hiệu cần đi khám?",
 ["Ngứa nhiều về đêm","Vảy dày, bám chặt, lan ra trán, sau tai","Đã đổi nhiều dầu gội mà không đỡ"],
 "tự mua thuốc bôi, hoặc gãi đến trầy xước.",
 ["Ngứa da đầu có nhiều nguyên nhân: gàu, viêm da tiết bã, vảy nến, dị ứng với thành phần mỹ phẩm, chấy, nấm da đầu.",
  "Mỗi nguyên nhân có cách điều trị khác nhau, nên tự điều trị kéo dài có thể làm chậm chẩn đoán đúng."],
 ["Ghi lại sản phẩm mới dùng gần đây (dầu gội, thuốc nhuộm)","Không gãi bằng móng, cắt ngắn móng tay","Ngưng sản phẩm nghi gây dị ứng"],
 "đi khám da liễu nếu ngứa kéo dài trên 2–3 tuần, có vảy dày, chảy dịch hoặc rụng tóc thành mảng.",
 "Ngứa da đầu kéo dài có nhiều nguyên nhân – cần đúng chẩn đoán để đúng cách chữa.",
 f"{AAD} – Seborrheic dermatitis; Scalp psoriasis","#NguaDaDau")

a(12,1,L2,"shield","Nấm da đầu có thể lây qua lược, mũ, gối",
 "Dùng chung lược, chung mũ bảo hiểm – có thể lây bệnh da đầu?",
 ["Cả nhà dùng chung lược, khăn tắm","Con đi học về gãi đầu","Mượn mũ bảo hiểm của người khác"],
 "nghĩ đồ dùng chung không sao vì \"người nhà cả\".",
 ["Nấm da đầu (tinea capitis) thường gặp ở trẻ em, có thể lây khi dùng chung lược, mũ, gối, khăn.",
  "Biểu hiện có thể là mảng tróc vảy, rụng tóc thành đám, chấm đen tại chỗ tóc gãy – cần bác sĩ chẩn đoán và điều trị bằng thuốc phù hợp."],
 ["Mỗi người một lược, một khăn","Giặt khăn, vỏ gối, mũ định kỳ","Không mượn mũ bảo hiểm; có thể dùng khăn lót riêng"],
 "khi trẻ có mảng tróc vảy, rụng tóc thành đám, cần đưa đi khám – thuốc bôi thông thường thường không đủ.",
 "Mỗi người nên dùng lược, khăn, mũ riêng để hạn chế lây nấm da đầu.",
 f"{AAD} – Tinea capitis (ringworm of the scalp)","#NamDaDau")

a(12,2,L2,"water","Nước gội cũng quan trọng: nước cứng, nước giếng khoan và tóc",
 "Ở nhà dùng nước giếng khoan, tóc khô, xỉn, có cặn trắng – vì sao?",
 ["Tóc khô ráp dù dùng dầu xả","Cặn trắng ở vòi sen, ấm đun nước","Bọt dầu gội ít, khó xả sạch"],
 "đổi dầu gội đắt tiền hơn.",
 ["Nước cứng chứa nhiều canxi, magie. Một nghiên cứu năm 2016 (Luqman và cộng sự, International Journal of Trichology) ghi nhận nước cứng có thể làm tóc giảm độ bền; tác động trên thực tế còn cần nghiên cứu thêm.",
  "Khoáng chất trong nước cứng có thể tạo cặn với dầu gội, khiến tóc xỉn, khó xả sạch."],
 ["Dùng bộ lọc vòi sen phù hợp nếu nước nhiều cặn","Xả tóc thật kỹ, có thể xả lại bằng nước đã lọc ở lần cuối","Dùng dầu xả đều đặn"],
 "kiểm tra chất lượng nước sinh hoạt; nước giếng khoan nên được xét nghiệm và xử lý phù hợp.",
 "Nước cứng có thể để lại cặn khoáng trên tóc, làm tóc xỉn và khô.",
 "Luqman và cộng sự, International Journal of Trichology (2016)","#NuocGoiDau")

a(13,1,L2,"shield","Mũ bảo hiểm, mồ hôi, khói bụi: chăm da đầu cho người đi xe máy",
 "Đội mũ bảo hiểm mỗi ngày – da đầu bạn chịu nóng, ẩm, bụi suốt bao lâu?",
 ["Tháo mũ ra là da đầu ẩm mồ hôi","Mũ ít khi được giặt","Tóc bết, có mùi vào cuối ngày"],
 "chịu đựng, về nhà mới gội.",
 ["Mũ bảo hiểm giữ nhiệt, mồ hôi và bã nhờn trên da đầu; lớp lót bên trong ít được giặt có thể tích tụ bụi bẩn.",
  "Đội mũ là bắt buộc và bảo vệ tính mạng – vấn đề chỉ là giữ mũ sạch và da đầu thoáng."],
 ["Dùng khăn hoặc mũ vải lót mỏng, giặt thường xuyên","Phơi mũ nơi thoáng, giặt lớp lót định kỳ","Về nhà tháo mũ, để da đầu thoáng khí, gội khi da đầu bết"],
 "luôn đội mũ bảo hiểm đạt chuẩn, và giữ vệ sinh lớp lót mũ.",
 "Giặt lớp lót mũ bảo hiểm định kỳ giúp da đầu sạch và đỡ ngứa.",
 f"{AAD} – Tips for healthy hair","#DaDauNguoiDiXeMay")

a(13,2,L2,"muscle","Massage da đầu: thư giãn và những nghiên cứu ban đầu",
 "Mỗi ngày 4 phút massage da đầu – có giúp tóc dày hơn?",
 ["Căng thẳng, đau đầu cuối ngày","Muốn tóc dày hơn mà không muốn dùng hóa chất","Nghe nói massage làm tóc mọc"],
 "massage mạnh, cào da đầu, hoặc không bao giờ massage.",
 ["Một nghiên cứu nhỏ của Koyama và cộng sự (Nhật Bản, 2016) trên 9 nam giới khỏe mạnh: massage da đầu 4 phút mỗi ngày trong 24 tuần làm sợi tóc dày hơn.",
  "Nghiên cứu còn rất nhỏ, chưa phải bằng chứng cho mọi người; nhưng massage nhẹ là cách thư giãn an toàn."],
 ["Massage bằng đầu ngón tay, xoay tròn nhẹ, 3–5 phút","Có thể làm khi gội đầu hoặc trước khi ngủ","Không cào, không dùng lực mạnh"],
 "coi massage là thói quen thư giãn, không thay thế điều trị khi rụng tóc bệnh lý.",
 "Massage da đầu nhẹ nhàng là thói quen thư giãn an toàn – bằng chứng mọc tóc còn hạn chế.",
 "Koyama và cộng sự, Eplasty (2016)","#MassageDaDau")

a(14,1,L2,"follicle","Lược và cách chải: chải sai làm gãy tóc nhiều hơn bạn nghĩ",
 "Chải từ chân lên ngọn khi tóc rối – vì sao tóc gãy rụng đầy lược?",
 ["Chải mạnh khi tóc còn ướt","Dùng lược răng dày, nhọn","Gỡ rối bằng cách giật mạnh"],
 "chải thật nhiều lần để tóc \"bóng\".",
 ["Tóc ướt dễ giãn và gãy hơn. Chải mạnh, giật rối làm bong lớp vảy keratin và gãy thân tóc.",
  "Viện Da liễu Hoa Kỳ khuyên tránh chải quá nhiều; quan niệm \"chải 100 lần\" là không cần thiết."],
 ["Gỡ rối bằng tay hoặc lược răng thưa khi tóc ướt","Chải từ ngọn trước, rồi dần lên gốc","Chỉ chải khi cần tạo kiểu, không chải quá nhiều"],
 "chải nhẹ, đúng lúc, bằng dụng cụ phù hợp.",
 "Gỡ rối từ ngọn lên gốc bằng lược răng thưa khi tóc ướt.",
 f"{AAD} – Tips for healthy hair","#ChaiTocDungCach")

a(14,2,LR,"follicle","Nhìn lại tuần 2: da đầu khỏe là nền móng của mái tóc",
 "Hai tuần rồi – da đầu bạn đã dễ chịu hơn chưa?",None,None,None,None,
 "chọn 1 điều: sấy khô da đầu trước khi ngủ, và giữ đều suốt tuần tới.",
 "Da đầu sạch, khô, thoáng là nền móng của mái tóc khỏe.",
 "Tổng hợp các bài ngày 8–14","#NhinLaiTuan2",
 R=["Da đầu có tính axit nhẹ – tránh gội bằng xà phòng kiềm","Bã nhờn là dầu bảo vệ tự nhiên – gội vừa đủ","Gàu liên quan nấm men Malassezia – đọc hoạt chất, để bọt 5 phút","Không ngủ khi da đầu còn ướt","Sấy cách 15 cm, di chuyển liên tục","Gội theo nhu cầu da đầu","Ngứa kéo dài: đi khám","Dùng lược, mũ, khăn riêng","Giặt lót mũ bảo hiểm","Chải nhẹ từ ngọn lên gốc"])

# ===== TUẦN 3: ĐỌC NHÃN DẦU GỘI =====
a(15,1,L3,"bottle","Đọc bảng thành phần dầu gội: thứ tự nói lên điều gì?",
 "Mặt sau chai dầu gội toàn tên tiếng Anh khó đọc – bắt đầu từ đâu?",
 ["Mua dầu gội vì quảng cáo \"thảo dược\"","Không bao giờ đọc mặt sau chai","Không biết thành phần chính là gì"],
 "tin vào chữ to ở mặt trước chai.",
 ["Thành phần mỹ phẩm ghi theo tên quốc tế INCI và thường được liệt kê theo thứ tự hàm lượng giảm dần; các thành phần dưới 1% có thể ghi theo thứ tự bất kỳ ở cuối.",
  "Vì vậy nếu \"chiết xuất thảo dược\" nằm cuối danh sách, hàm lượng có thể rất nhỏ so với chất tạo bọt, nước ở đầu danh sách."],
 ["Đọc 5 thành phần đầu: đó là \"bộ khung\" của sản phẩm","Tìm chất tạo bọt chính (thường ngay sau Aqua/Water)","Ghi lại thành phần từng khiến bạn ngứa, kích ứng"],
 "đọc nhãn trước khi mua – thói quen nhỏ giúp bạn chọn đúng hơn quảng cáo.",
 "Thành phần thường xếp theo hàm lượng giảm dần – 5 thành phần đầu là \"bộ khung\".",
 "Quy định ghi nhãn thành phần mỹ phẩm (INCI) của EU và ASEAN","#DocNhanDauGoi")

a(15,2,L3,"flask","Chất tạo bọt trong dầu gội: 3 nhóm chính",
 "Bọt nhiều có phải sạch hơn?",
 ["Thích dầu gội nhiều bọt","Dầu gội ít bọt thì nghĩ là kém","Gội nhiều bọt mà da đầu khô"],
 "chọn dầu gội theo lượng bọt.",
 ["Chất hoạt động bề mặt là thành phần làm sạch chính. Nhóm anion (như Sodium Lauryl Sulfate, Sodium Laureth Sulfate) tạo bọt và làm sạch mạnh; nhóm lưỡng tính (như Cocamidopropyl Betaine) dịu hơn; nhóm không ion (như Decyl Glucoside, Coco-Glucoside) rất dịu.",
  "Nhà sản xuất thường phối hợp nhiều nhóm để cân bằng giữa làm sạch và dịu nhẹ. Bọt nhiều không đồng nghĩa sạch hơn."],
 ["Da đầu dầu nhiều: có thể hợp dầu gội làm sạch mạnh hơn","Da đầu nhạy cảm, khô: ưu tiên chất tạo bọt dịu","Quan sát cảm giác da đầu sau 2 tuần để đánh giá"],
 "chọn chất làm sạch phù hợp loại da đầu, không chọn theo lượng bọt.",
 "Bọt nhiều không có nghĩa là sạch hơn.",
 "Tài liệu hóa mỹ phẩm về chất hoạt động bề mặt; Gavazzoni Dias (2015)","#ChatTaoBot")

a(16,1,L3,"flask","Sulfate (SLS, SLES): xấu hay chỉ là \"không hợp với mọi người\"?",
 "Dầu gội có sulfate gây rụng tóc, ung thư? Sự thật nằm ở đâu?",
 ["Đọc trên mạng sulfate độc hại","Vứt hết dầu gội có SLS","Hoặc ngược lại, gội SLS mà da đầu luôn khô ngứa"],
 "nghe theo lời đồn hai chiều mà không biết cơ thể mình phản ứng thế nào.",
 ["SLS và SLES là chất làm sạch mạnh, dùng phổ biến. Các cơ quan đánh giá an toàn mỹ phẩm như Hội đồng Đánh giá Thành phần Mỹ phẩm Hoa Kỳ (CIR) đánh giá chúng an toàn trong sản phẩm rửa trôi ở nồng độ phù hợp.",
  "SLS có thể gây kích ứng ở da nhạy cảm, đặc biệt khi tiếp xúc lâu; có thể làm tóc nhuộm phai màu nhanh hơn. Chưa có bằng chứng sulfate trong dầu gội gây ung thư."],
 ["Da đầu khỏe, nhiều dầu: dầu gội có sulfate có thể vẫn phù hợp","Da đầu nhạy cảm, tóc nhuộm: thử loại không sulfate","Xả thật sạch, không để bọt lưu lâu trên da"],
 "đánh giá bằng cảm nhận của da đầu mình, không theo lời đồn \"độc hại\".",
 "Sulfate làm sạch mạnh: hợp da đầu dầu, có thể không hợp da nhạy cảm, tóc nhuộm.",
 "Cosmetic Ingredient Review (CIR) – SLS/SLES safety assessments","#Sulfate")

a(16,2,L3,"leaf","Dầu gội không sulfate: ai nên dùng, và kỳ vọng gì?",
 "Đổi sang dầu gội không sulfate – sao thấy tóc chưa sạch, ít bọt?",
 ["Mới chuyển sang dầu gội \"sulfate-free\"","Thấy ít bọt, tưởng chưa sạch nên gội 3 lần","Tóc bết nhanh hơn"],
 "dùng lượng nhiều hơn hoặc gội nhiều lần.",
 ["Dầu gội không sulfate thường dùng chất làm sạch dịu hơn, nên ít bọt và làm sạch nhẹ hơn – phù hợp da đầu nhạy cảm, tóc khô, tóc đã nhuộm, uốn.",
  "Với da đầu rất nhiều dầu hoặc dùng nhiều sản phẩm tạo kiểu, có thể cần gội 2 lần hoặc xen kẽ với dầu gội làm sạch mạnh hơn."],
 ["Làm ướt tóc thật kỹ trước khi thoa để dễ tạo bọt","Gội 2 lần nếu da đầu nhiều dầu: lần 1 làm sạch, lần 2 massage","Dùng 2–3 tuần mới đánh giá"],
 "chọn sản phẩm theo nhu cầu; \"không sulfate\" không mặc nhiên là tốt hơn cho mọi người.",
 "\"Không sulfate\" là dịu hơn – không có nghĩa là tốt hơn cho tất cả mọi người.",
 "Tài liệu hóa mỹ phẩm về chất hoạt động bề mặt dịu nhẹ","#SulfateFree")

a(17,1,L3,"drop","Silicone trong dầu gội, dầu xả: phủ bóng hay \"bít tắc\"?",
 "Silicone làm tóc bóng giả, gây bết và rụng tóc – có đúng không?",
 ["Thấy chữ \"-cone\" trên nhãn là lo","Tóc mảnh dùng dầu xả nặng thì bết","Không rõ silicone làm gì"],
 "tránh hoàn toàn hoặc dùng thật nhiều.",
 ["Silicone như dimethicone tạo lớp màng mỏng trên sợi tóc, giảm ma sát, giảm xơ rối, giúp tóc bóng và giảm gãy khi chải – đặc biệt hữu ích với tóc hư tổn.",
  "Silicone không thấm vào nang tóc gây rụng tóc. Với tóc mảnh, dùng nhiều có thể làm tóc nặng, bết; một số loại có thể tích tụ nếu không gội sạch."],
 ["Tóc hư tổn, xơ: silicone ở dầu xả, dưỡng ngọn có thể có ích","Tóc mảnh, dễ bết: dùng lượng ít, tránh chân tóc","Thỉnh thoảng gội làm sạch kỹ hơn nếu dùng nhiều sản phẩm"],
 "dùng đúng chỗ (thân và ngọn tóc), đúng lượng.",
 "Silicone giúp giảm ma sát, giảm gãy tóc – dùng ở ngọn, lượng vừa phải.",
 "Tài liệu hóa mỹ phẩm về chất dưỡng tóc; CIR – dimethicone","#Silicone")

a(17,2,L3,"bottle","Dầu xả hoạt động thế nào? Vì sao không nên bỏ qua",
 "Gội xong bỏ qua dầu xả cho nhanh – tóc bạn mất gì?",
 ["Không dùng dầu xả vì sợ bết","Tóc rối, khó chải sau gội","Ngọn tóc chẻ, xơ"],
 "chỉ dùng dầu gội \"2 trong 1\" hoặc bỏ qua dầu xả.",
 ["Sợi tóc hư tổn mang điện tích âm. Dầu xả chứa chất mang điện tích dương bám vào vùng tóc hư, làm mịn lớp vảy, giảm tĩnh điện và rối.",
  "Viện Da liễu Hoa Kỳ khuyên dùng dầu xả sau mỗi lần gội để cải thiện vẻ ngoài và giảm hư tổn do chải."],
 ["Vắt bớt nước rồi mới thoa dầu xả","Thoa từ thân xuống ngọn, tránh da đầu nếu da đầu dầu","Để 1–3 phút rồi xả sạch"],
 "dùng dầu xả sau mỗi lần gội, tập trung ở phần ngọn.",
 "Dầu xả bám vào vùng tóc hư, làm mịn lớp vảy và giảm rối.",
 f"{AAD} – Tips for healthy hair","#DauXa")

a(18,1,L3,"flask","Chất bảo quản: vì sao dầu gội nào cũng cần?",
 "Dầu gội \"không chất bảo quản\" – an toàn hơn hay rủi ro hơn?",
 ["Sợ chất bảo quản độc hại","Tự pha dầu gội tại nhà, để cả tháng","Mua sản phẩm ghi \"không chất bảo quản\" mà không biết bảo quản thế nào"],
 "nghĩ \"không chất bảo quản\" là tốt nhất.",
 ["Sản phẩm có nước là môi trường cho vi khuẩn, nấm mốc phát triển – đặc biệt khi để trong nhà tắm ẩm và nhúng tay vào. Chất bảo quản giúp sản phẩm an toàn trong suốt thời gian sử dụng.",
  "Các chất bảo quản phổ biến như phenoxyethanol, một số paraben được phép dùng với giới hạn nồng độ theo quy định. Sản phẩm không chất bảo quản cần bao bì và cách dùng đặc biệt."],
 ["Đóng nắp sau khi dùng, không để nước vào chai","Dùng hết trong thời hạn ghi sau khi mở (biểu tượng hộp mở, ví dụ 12M)","Nước gội tự nấu: chỉ dùng trong ngày"],
 "chọn sản phẩm có nguồn gốc rõ ràng, đã được công bố; quan trọng là đúng loại, đúng nồng độ.",
 "Sản phẩm có nước cần chất bảo quản để không nhiễm vi sinh khi dùng.",
 "Quy định mỹ phẩm EU (EC 1223/2009) – danh mục chất bảo quản","#ChatBaoQuan")

a(18,2,L3,"shield","Methylisothiazolinone (MIT): chất bảo quản cần lưu ý nếu bạn hay bị dị ứng",
 "Ngứa, đỏ da đầu sau khi đổi dầu gội – có thể là do chất bảo quản?",
 ["Da đầu, trán, cổ ngứa đỏ sau dùng sản phẩm mới","Dị ứng lặp lại dù đổi nhãn hàng","Không biết nghi ngờ thành phần nào"],
 "đổi dầu gội liên tục mà không đọc thành phần chung.",
 ["Methylisothiazolinone (MIT) và methylchloroisothiazolinone là chất bảo quản từng gây nhiều ca dị ứng tiếp xúc.",
  "Liên minh châu Âu đã cấm MIT trong sản phẩm lưu lại trên da (như kem dưỡng) và giới hạn nồng độ rất thấp trong sản phẩm rửa trôi như dầu gội."],
 ["Đọc nhãn tìm \"Methylisothiazolinone\"","Ghi lại tên thành phần mỗi lần bị kích ứng để tìm điểm chung","Thử sản phẩm mới ở vùng da nhỏ sau tai trước khi dùng"],
 "nếu dị ứng lặp lại, đi khám da liễu để làm test áp (patch test) xác định chất gây dị ứng.",
 "EU cấm MIT trong mỹ phẩm lưu lại trên da và giới hạn chặt trong dầu gội.",
 "Ủy ban châu Âu – Quy định (EU) 2016/1198 và 2017/1224 về MIT","#DiUngMyPham")

a(19,1,L3,"flask","\"Fragrance/Parfum\" – một chữ trên nhãn có thể là hàng chục chất",
 "Dầu gội thơm lâu – có ảnh hưởng đến da đầu nhạy cảm?",
 ["Thích mùi thơm nồng lưu lâu","Da đầu, gáy hay ngứa","Hắt hơi khi dùng một số sản phẩm"],
 "chọn sản phẩm thơm nhất.",
 ["Trên nhãn, \"Fragrance\" hoặc \"Parfum\" là hỗn hợp nhiều chất tạo mùi. Hương liệu là một trong những nguyên nhân phổ biến gây viêm da tiếp xúc dị ứng do mỹ phẩm, theo Viện Da liễu Hoa Kỳ.",
  "Tinh dầu thiên nhiên cũng chứa các chất có thể gây dị ứng (như limonene, linalool khi bị oxy hóa)."],
 ["Da nhạy cảm: ưu tiên sản phẩm không hương liệu (fragrance-free)","Lưu ý \"unscented\" có thể vẫn chứa chất che mùi","Thử ở vùng da nhỏ trước khi dùng"],
 "người da nhạy cảm nên chọn sản phẩm không hương liệu.",
 "Hương liệu là một trong những nguyên nhân phổ biến gây dị ứng do mỹ phẩm.",
 f"{AAD} – Contact dermatitis; quy định ghi nhãn chất gây dị ứng hương liệu của EU","#HuongLieu")

a(19,2,L3,"scale","Dầu gội pH bao nhiêu là phù hợp?",
 "Vì sao gội xà bông cục tóc rít, còn dầu gội thì mềm hơn?",
 ["Dùng xà bông cục, bánh xà phòng để gội","Tóc rít, khó chải","Da đầu căng sau gội"],
 "nghĩ xà bông tự nhiên luôn tốt cho tóc.",
 ["Xà phòng truyền thống có tính kiềm (pH thường khoảng 9–10). Tổng quan của Gavazzoni Dias và cộng sự (2014) đề xuất dầu gội nên có pH không cao hơn 5,5 để giảm ma sát và xơ rối.",
  "Một số \"bánh gội\" hiện nay là chất làm sạch tổng hợp dạng bánh (syndet) có pH thấp hơn xà phòng – cần đọc thành phần."],
 ["Không gội bằng xà phòng tắm thường","Nếu thích dầu gội dạng bánh, chọn loại syndet ghi rõ thành phần","Dùng dầu xả sau gội để làm mềm tóc"],
 "ưu tiên dầu gội có pH hơi axit hoặc trung tính.",
 "Xà phòng thường có tính kiềm; dầu gội pH ≤ 5,5 giúp giảm xơ rối.",
 "Gavazzoni Dias và cộng sự, International Journal of Trichology (2014)","#PHDauGoi")

a(20,1,L3,"dna","Keratin thủy phân và collagen thủy phân: \"vá\" sợi tóc như thế nào?",
 "Dầu ủ ghi \"keratin\", \"collagen\" – thực sự làm gì cho tóc hư?",
 ["Tóc tẩy, nhuộm nhiều lần, xơ như rơm","Mua dầu ủ \"phục hồi keratin\"","Không biết có tác dụng thật không"],
 "kỳ vọng tóc hư \"mọc lại\" như mới.",
 ["Protein thủy phân (như keratin, collagen, protein lúa mì) được cắt thành phân tử nhỏ, có thể bám lên bề mặt và lấp những chỗ lớp vảy bị hở, giúp tóc mượt, giảm gãy.",
  "Tác dụng mang tính tạm thời – trôi dần qua các lần gội. Không sản phẩm nào biến tóc hư thành tóc mới hoàn toàn."],
 ["Dùng mặt nạ có protein thủy phân 1 lần/tuần cho tóc hư","Thoa ở thân và ngọn, để theo hướng dẫn, xả sạch","Kết hợp giảm nhiệt, giảm hóa chất"],
 "protein thủy phân hỗ trợ tóc hư; điều quan trọng hơn là ngừng các tác nhân gây hư.",
 "Protein thủy phân bám và \"lấp\" chỗ hở trên sợi tóc – tác dụng tạm thời, cần dùng đều.",
 "Tài liệu hóa mỹ phẩm về protein thủy phân trong chăm sóc tóc","#KeratinThuyPhan")

a(20,2,L3,"scale","Cân bằng protein – độ ẩm: dưỡng quá nhiều cũng hỏng",
 "Ủ tóc keratin liên tục mà tóc càng cứng, giòn – vì sao?",
 ["Ủ protein mỗi lần gội","Tóc cứng, giòn, dễ gãy","Hoặc tóc mềm oặt, mất nếp, quá ẩm"],
 "nghĩ dưỡng càng nhiều càng tốt.",
 ["Tóc cần cân bằng: protein giúp tóc chắc, chất dưỡng ẩm giúp tóc mềm và đàn hồi.",
  "Dùng quá nhiều protein có thể khiến tóc cứng, giòn; quá nhiều dưỡng ẩm có thể khiến tóc mềm oặt, khó vào nếp."],
 ["Tóc cứng, giòn: giảm protein, tăng dưỡng ẩm (glycerin, panthenol, dầu dưỡng)","Tóc mềm oặt, dễ giãn: bổ sung protein 1 lần/tuần","Ghi lịch ủ để theo dõi phản ứng của tóc"],
 "chăm tóc theo phản ứng thực tế của sợi tóc, xen kẽ hợp lý.",
 "Quá nhiều protein làm tóc cứng giòn; quá nhiều dưỡng ẩm làm tóc mềm oặt.",
 "Tài liệu khoa học tóc về chăm sóc tóc hư tổn","#CanBangDuongToc")

a(21,1,L3,"drop","Panthenol, glycerin, ceramide: \"đội dưỡng ẩm\" thầm lặng",
 "Đọc nhãn thấy Panthenol, Glycerin – là gì, có tốt cho tóc không?",
 ["Không hiểu tên các thành phần","Tóc khô, xơ sau mùa hanh","Chỉ chú ý thành phần \"nổi tiếng\""],
 "bỏ qua các thành phần quen thuộc vì nghĩ không có tác dụng.",
 ["Panthenol (tiền vitamin B5) và glycerin là chất giữ ẩm, giúp tóc mềm và đàn hồi hơn.",
  "Ceramide là thành phần tự nhiên giữa các lớp vảy của tóc; sản phẩm bổ sung ceramide giúp hỗ trợ lớp bảo vệ của sợi tóc hư tổn."],
 ["Tóc khô: tìm sản phẩm có glycerin, panthenol","Tóc hư do hóa chất: cân nhắc sản phẩm có ceramide","Mùa hanh khô: tăng dưỡng ẩm cho ngọn tóc"],
 "những thành phần \"bình thường\" nhưng có cơ chế rõ ràng thường đáng tin hơn tên gọi quảng cáo.",
 "Panthenol, glycerin giữ ẩm; ceramide hỗ trợ lớp bảo vệ của sợi tóc.",
 "Tài liệu hóa mỹ phẩm về chất dưỡng ẩm cho tóc","#ThanhPhanDuongAm")

a(21,2,LR,"bottle","Nhìn lại tuần 3: đọc nhãn – chọn đúng – dùng đủ",
 "Ba tuần rồi – bạn đã lật mặt sau chai dầu gội nhà mình chưa?",None,None,None,None,
 "lấy chai dầu gội ở nhà, đọc 5 thành phần đầu và bình luận kể mình thấy gì nhé.",
 "Đọc nhãn là cách nhanh nhất để không bị quảng cáo dẫn dắt.",
 "Tổng hợp các bài ngày 15–21","#NhinLaiTuan3",
 R=["Thành phần xếp theo hàm lượng giảm dần – xem 5 thành phần đầu","Bọt nhiều không có nghĩa là sạch hơn","Sulfate: hợp da dầu, có thể không hợp da nhạy cảm","Không sulfate là dịu hơn, không phải tốt hơn cho mọi người","Silicone dùng ở ngọn, lượng vừa","Dầu xả sau mỗi lần gội","Chất bảo quản cần thiết – lưu ý MIT nếu hay dị ứng","Da nhạy cảm: chọn không hương liệu","Protein thủy phân hỗ trợ tóc hư, dùng cân bằng"])

# ===== TUẦN 4: DÂN GIAN, ĐÔNG TÂY Y, PHỤC HỒI =====
a(22,1,L4,"leaf","Nấu nước bồ kết, vỏ bưởi, sả để gội: hay, nhưng cần đúng cách",
 "Gội đầu bằng nước bồ kết như bà, như mẹ – lợi ích và những điều cần lưu ý?",
 ["Muốn gội bằng thảo dược tự nấu","Nấu một nồi dùng cả tuần","Bị cay mắt, ngứa da đầu sau khi gội"],
 "nấu đặc, để lâu ngày, gội thường xuyên.",
 ["Quả bồ kết chứa saponin – chất tạo bọt tự nhiên có khả năng làm sạch. Vỏ bưởi, sả chủ yếu đem lại mùi thơm.",
  "Nước nấu không có chất bảo quản nên dễ hỏng, lên men khi để lâu. Saponin có thể gây cay mắt, kích ứng ở người nhạy cảm."],
 ["Nấu vừa đủ một lần gội, dùng trong ngày","Lọc kỹ bã, để nguội vừa ấm trước khi gội","Thử ở vùng da nhỏ, nhắm mắt khi xả"],
 "gội thảo dược tự nấu là lựa chọn được – miễn là sạch, mới, và bạn không bị kích ứng.",
 "Nước gội thảo dược tự nấu nên dùng trong ngày – không có chất bảo quản nên dễ hỏng.",
 "Tài liệu về saponin trong thực vật; kinh nghiệm dân gian Việt Nam","#GoiDauBoKet")

a(22,2,L4,"water","Gội tóc bằng nước vo gạo: điều nghiên cứu nói và chưa nói",
 "Nước vo gạo giúp tóc dài, mượt như phụ nữ Dao Đỏ – có cơ sở khoa học?",
 ["Thấy clip ủ nước vo gạo lên men","Để nước vo gạo vài ngày cho chua","Da đầu có mùi, ngứa sau khi dùng"],
 "ủ nước vo gạo lên men lâu ngày rồi gội.",
 ["Nước vo gạo có một số chất như tinh bột, inositol. Các nghiên cứu hiện có phần lớn là thí nghiệm nhỏ hoặc trong phòng thí nghiệm; chưa đủ để khẳng định giúp tóc mọc nhanh.",
  "Để lên men lâu có thể sinh vi khuẩn, nấm, gây mùi và kích ứng, đặc biệt với da đầu nhạy cảm."],
 ["Nếu muốn thử: dùng nước vo gạo mới, xả lại bằng nước sạch","Không để lên men nhiều ngày","Ngưng ngay nếu ngứa, nổi mẩn"],
 "coi đây là thói quen truyền thống để thử nghiệm nhẹ, không phải phương pháp điều trị.",
 "Nước vo gạo nên dùng mới, xả lại bằng nước sạch – không ủ lên men lâu ngày.",
 "Tài liệu khoa học về nước vo gạo trong chăm sóc tóc (nghiên cứu nhỏ)","#NuocVoGao")

a(23,1,L4,"drop","Tinh dầu hương thảo: nghiên cứu năm 2015 nói gì?",
 "Tinh dầu hương thảo giúp mọc tóc như thuốc – thật hay phóng đại?",
 ["Thấy clip review tinh dầu hương thảo","Nhỏ trực tiếp tinh dầu lên da đầu","Kỳ vọng tóc mọc trong vài tuần"],
 "dùng tinh dầu nguyên chất, nhiều giọt, mỗi ngày.",
 ["Nghiên cứu của Panahi và cộng sự (2015) trên 100 người bị rụng tóc nội tiết: sau 6 tháng, nhóm dùng tinh dầu hương thảo có kết quả tương đương nhóm dùng minoxidil 2%, ít ngứa da đầu hơn.",
  "Đây là một nghiên cứu nhỏ, cần thêm bằng chứng; tinh dầu nguyên chất đậm đặc có thể gây kích ứng nếu không pha loãng."],
 ["Luôn pha loãng tinh dầu với dầu nền trước khi thoa","Thử ở vùng da nhỏ sau tai 24–48 giờ","Kiên nhẫn: nghiên cứu đánh giá sau 6 tháng"],
 "rụng tóc bệnh lý cần bác sĩ chẩn đoán; tinh dầu chỉ là lựa chọn hỗ trợ có bằng chứng ban đầu.",
 "Một nghiên cứu năm 2015 cho thấy tinh dầu hương thảo có tiềm năng – cần pha loãng khi dùng.",
 "Panahi và cộng sự, SKINmed (2015)","#TinhDauHuongThao")

a(23,2,L4,"flask","Pha loãng tinh dầu đúng cách – an toàn trước, hiệu quả sau",
 "Tinh dầu thiên nhiên có cần pha loãng? Bao nhiêu giọt là đủ?",
 ["Nhỏ tinh dầu nguyên chất lên da","Dùng nhiều loại tinh dầu cùng lúc","Bỏng rát, đỏ da sau khi dùng"],
 "nghĩ \"thiên nhiên\" thì an toàn tuyệt đối.",
 ["Tinh dầu là chất cô đặc từ thực vật, có thể gây kích ứng, dị ứng, đặc biệt khi bôi nguyên chất. Một số tinh dầu họ cam chanh có thể gây nhạy cảm với ánh nắng.",
  "Hướng dẫn phổ biến cho người lớn là pha loãng khoảng 1–2% trong dầu nền (khoảng 1–2 giọt tinh dầu cho 5 ml dầu nền như dầu dừa, dầu oliu, dầu jojoba)."],
 ["Pha 1–2 giọt tinh dầu với 1 thìa cà phê dầu nền","Thoa lên da đầu, massage nhẹ, để 30 phút đến vài giờ rồi gội","Bảo quản tinh dầu nơi mát, xa tầm tay trẻ em"],
 "không dùng tinh dầu cho phụ nữ mang thai, trẻ nhỏ khi chưa hỏi ý kiến nhân viên y tế.",
 "Pha loãng 1–2% (1–2 giọt cho 5 ml dầu nền) trước khi thoa lên da đầu.",
 "Hướng dẫn an toàn tinh dầu; NCCIH – Aromatherapy","#PhaLoangTinhDau")

a(24,1,L4,"drop","Dầu dừa và tóc: nghiên cứu về giảm mất protein",
 "Ủ dầu dừa trước khi gội – thói quen của bà có cơ sở khoa học không?",
 ["Tóc khô, xơ, dễ gãy","Nghe nói dầu dừa làm tóc bết, nặng","Không biết nên bôi trước hay sau gội"],
 "bôi thật nhiều dầu dừa lên cả da đầu và để qua đêm.",
 ["Nghiên cứu của Rele và Mohile (2003) cho thấy dầu dừa có thể thấm vào sợi tóc và giúp giảm mất protein khi dùng trước hoặc sau khi gội, nhờ cấu trúc axit lauric phân tử nhỏ.",
  "Dầu khoáng và dầu hướng dương trong cùng nghiên cứu không cho kết quả tương tự."],
 ["Thoa một lượng nhỏ dầu dừa lên thân và ngọn tóc 15–30 phút trước khi gội","Tránh thoa nhiều lên da đầu nếu da đầu dầu, có gàu","Gội sạch như bình thường"],
 "dầu dừa là lựa chọn đơn giản, rẻ cho tóc khô – dùng ở thân và ngọn, lượng vừa.",
 "Dầu dừa thoa trước khi gội có thể giúp giảm mất protein ở sợi tóc.",
 "Rele & Mohile, Journal of Cosmetic Science (2003)","#DauDuaChoToc")

a(24,2,L4,"drop","Dầu thực vật cho tóc: dầu oliu, argan, jojoba – dùng sao cho đúng",
 "Bôi dầu dưỡng lên da đầu cho tóc mọc – có thể làm gàu nặng hơn?",
 ["Bôi dầu lên da đầu hằng ngày","Da đầu bết, gàu nhiều hơn","Không phân biệt dầu cho da đầu và dầu cho ngọn"],
 "bôi dầu khắp da đầu với hy vọng nuôi chân tóc.",
 ["Dầu thực vật chủ yếu phủ lên bề mặt sợi tóc, giúp giảm ma sát, khóa ẩm, làm bóng ngọn tóc.",
  "Nấm men gây gàu Malassezia sử dụng chất béo trên da đầu; bôi nhiều dầu lên da đầu đang có gàu có thể làm tình trạng nặng hơn."],
 ["Thoa 1–2 giọt dầu dưỡng lên ngọn tóc sau khi sấy","Da đầu dầu, có gàu: tránh bôi dầu lên da đầu","Chọn dầu nhẹ cho tóc mảnh"],
 "dầu dưỡng dành cho ngọn tóc; da đầu cần sạch và thoáng.",
 "Dầu dưỡng dành cho ngọn tóc; da đầu có gàu nên tránh bôi nhiều dầu.",
 f"{AAD} – Dandruff; tài liệu khoa học tóc","#DauDuongToc")

a(25,1,L5,"sun","Hư tổn do nhiệt: máy duỗi, máy uốn làm gì với sợi tóc?",
 "Ngày nào cũng duỗi, uốn tóc – sợi tóc bạn đang chịu nhiệt độ bao nhiêu?",
 ["Dùng máy duỗi mỗi sáng","Để nhiệt độ cao nhất cho nhanh","Nghe tiếng \"xèo\" khi kẹp tóc còn ẩm"],
 "dùng nhiệt cao mỗi ngày, kẹp khi tóc chưa khô hẳn.",
 ["Nhiệt độ cao làm hỏng lớp vảy và protein keratin bên trong sợi tóc. Kẹp nóng khi tóc còn ướt có thể làm nước trong sợi tóc sôi, gây bọng khí và gãy tóc.",
  "Viện Da liễu Hoa Kỳ khuyên hạn chế dụng cụ nhiệt, dùng ở mức nhiệt thấp nhất có hiệu quả."],
 ["Chỉ dùng máy kẹp khi tóc đã khô hoàn toàn","Giảm nhiệt độ, giảm số ngày dùng trong tuần","Dùng xịt bảo vệ nhiệt trước khi dùng dụng cụ nhiệt"],
 "giảm tần suất và nhiệt độ – cách đơn giản nhất để tóc ít hư.",
 "Không kẹp duỗi khi tóc còn ướt – nước trong sợi tóc có thể sôi và làm gãy tóc.",
 f"{AAD} – Hairstyles that pull can cause hair loss; Tips for healthy hair","#HuTonDoNhiet")

a(25,2,L5,"flask","Nhuộm, tẩy, uốn, duỗi: hóa chất thay đổi sợi tóc thế nào?",
 "Vì sao tóc tẩy, nhuộm nhiều lần lại xơ như rơm?",
 ["Nhuộm màu thời trang, tẩy nhiều lần","Uốn, duỗi, nhuộm cùng lúc","Tóc khô, đứt khi chải"],
 "làm nhiều dịch vụ hóa chất liên tiếp, cách nhau ngắn.",
 ["Thuốc tẩy và nhuộm oxy hóa phá vỡ sắc tố, đồng thời làm tổn thương lớp vảy. Uốn, duỗi hóa chất phá và tái tạo các liên kết disulfide giữ cấu trúc sợi tóc.",
  "Viện Da liễu Hoa Kỳ khuyên giãn khoảng cách giữa các lần nhuộm, chọn màu gần màu tự nhiên, và chỉ làm một dịch vụ hóa chất tại một thời điểm."],
 ["Giãn lịch nhuộm, ưu tiên nhuộm chân tóc mới mọc","Không uốn/duỗi và nhuộm trong cùng một lần","Dùng dầu xả, mặt nạ dưỡng sau mỗi lần xử lý hóa chất"],
 "chọn ít dịch vụ hóa chất hơn và giãn lịch – tóc cần thời gian.",
 "Không uốn/duỗi và nhuộm cùng lúc; giãn lịch giữa các lần nhuộm.",
 f"{AAD} – How to reduce damage to colored hair","#TocNhuomUonDuoi")

a(26,1,L5,"shield","Trước khi làm tóc ở salon: 5 câu hỏi nên hỏi",
 "Ngồi ghế salon, bạn có biết thợ đang dùng gì lên tóc mình?",
 ["Không hỏi tên sản phẩm, thành phần","Làm nhiều dịch vụ trong một lần cho tiết kiệm thời gian","Rát da đầu nhưng ngại nói"],
 "tin hoàn toàn, chịu rát cho \"lên màu đẹp\".",
 ["Một số sản phẩm duỗi tóc \"keratin\" có thể giải phóng formaldehyde khi gia nhiệt; Cơ quan Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) đã cảnh báo về các sản phẩm này.",
  "Bỏng rát da đầu khi nhuộm, tẩy là dấu hiệu cần dừng lại, không phải dấu hiệu thuốc \"đang ăn\"."],
 ["Hỏi tên sản phẩm, có chứa formaldehyde hay chất giải phóng formaldehyde không","Nói rõ tiền sử dị ứng, da đầu nhạy cảm","Yêu cầu dừng ngay nếu thấy rát, nóng"],
 "làm test dị ứng trước 48 giờ với thuốc nhuộm, theo khuyến cáo trên nhãn sản phẩm.",
 "Bỏng rát da đầu khi nhuộm, tẩy là tín hiệu cần dừng lại ngay.",
 "FDA – Hair smoothing products that release formaldehyde; hướng dẫn test dị ứng thuốc nhuộm","#AnToanKhiLamToc")

a(26,2,L5,"hair","Nhận biết tóc đã hư tổn – và sự thật về \"hàn\" ngọn chẻ",
 "Tóc chẻ ngọn có \"dán\" lại được bằng sản phẩm?",
 ["Ngọn tóc chẻ đôi, chẻ ba","Tóc giãn dài rồi đứt khi kéo nhẹ","Tóc xỉn, rối dù dưỡng nhiều"],
 "mua sản phẩm \"hàn ngọn chẻ\" và không bao giờ cắt tỉa.",
 ["Ngọn chẻ là khi lớp vảy bảo vệ đã mất, phần lõi sợi tóc tách ra. Sản phẩm có thể tạm thời dính các phần tách lại, làm tóc mượt hơn, nhưng không phục hồi vĩnh viễn.",
  "Nếu không cắt, vết chẻ có thể lan dần lên thân tóc."],
 ["Tỉa ngọn chẻ mỗi 2–3 tháng","Kiểm tra: kéo nhẹ sợi tóc ướt – giãn nhiều rồi đứt là dấu hiệu yếu","Giảm nhiệt, giảm hóa chất, dùng dầu xả đều"],
 "cắt tỉa là cách duy nhất loại bỏ ngọn chẻ; sản phẩm giúp phòng ngừa và làm đẹp tạm thời.",
 "Ngọn chẻ không thể \"hàn\" vĩnh viễn – cắt tỉa định kỳ là cách xử lý.",
 "Tài liệu khoa học tóc về hư tổn sợi tóc","#NgonChe")

a(27,1,L5,"leaf","Lộ trình phục hồi tóc hư tại nhà trong 4 tuần",
 "Tóc đã hư vì nhuộm, uốn – bắt đầu cứu tóc từ đâu?",
 ["Tóc khô, xơ, rối sau nhiều lần làm hóa chất","Dùng lẫn lộn nhiều sản phẩm","Không biết thứ tự chăm sóc"],
 "mua cả bộ sản phẩm đắt tiền rồi dùng không đều.",
 ["Tóc đã hư không tự lành, nhưng có thể làm chậm hư tổn và giúp tóc trông khỏe hơn trong lúc chờ tóc mới mọc.",
  "Nguyên tắc: ngừng tác nhân gây hư → làm sạch dịu nhẹ → dưỡng ẩm đều → bổ sung protein vừa phải → bảo vệ khỏi nhiệt, nắng, ma sát."],
 ["Tuần 1–2: dầu gội dịu, dầu xả mỗi lần gội, ngừng dụng cụ nhiệt","Tuần 2–4: mặt nạ dưỡng ẩm 1 lần/tuần, xen kẽ mặt nạ có protein thủy phân","Hằng ngày: dầu dưỡng ngọn, chải nhẹ, buộc lỏng, tỉa ngọn chẻ"],
 "kiên trì những bước đơn giản thường hiệu quả hơn đổi sản phẩm liên tục.",
 "Ngừng tác nhân gây hư trước – rồi mới dưỡng ẩm và bổ sung protein vừa phải.",
 f"{AAD} – Tips for healthy hair; tài liệu khoa học tóc","#PhucHoiTocHu")

a(27,2,L5,"bowl","Nuôi tóc từ bên trong: sắt, kẽm, vitamin D – và khi nào quá liều lại gây rụng tóc",
 "Uống thật nhiều vitamin cho tóc – vì sao có người lại rụng tóc nhiều hơn?",
 ["Uống nhiều viên vitamin cùng lúc","Ăn kiêng, bỏ bữa","Tóc rụng, móng giòn, mệt mỏi"],
 "tự mua viên uống liều cao.",
 ["Thiếu sắt có liên quan đến rụng tóc ở phụ nữ. Tuy nhiên, theo Viện Da liễu Hoa Kỳ, dùng quá nhiều vitamin A hoặc selen có thể gây rụng tóc.",
  "Bổ sung chỉ có ích khi cơ thể thật sự thiếu – điều cần xét nghiệm để biết."],
 ["Ăn đủ nhóm: đạm, rau xanh đậm, trái cây, ngũ cốc","Phụ nữ có kinh nguyệt nhiều, mệt mỏi: hỏi bác sĩ về xét nghiệm sắt","Không tự uống nhiều viên có cùng vitamin A, selen"],
 "xét nghiệm trước, bổ sung sau – theo hướng dẫn của bác sĩ.",
 "Quá nhiều vitamin A hoặc selen có thể gây rụng tóc.",
 f"{AAD} – Hair loss: Who gets and causes","#ToiTuBenTrong")

a(28,1,L4,"leaf","Đông y và Tây y nhìn mái tóc: hai góc nhìn, một điểm chung",
 "\"Tóc là phần dư của huyết\" – Đông y nói gì, khoa học hiện đại nói gì?",
 ["Nghe nhiều bài thuốc nam, thuốc bắc cho tóc","Tự sắc uống hà thủ ô","Không biết tin vào đâu"],
 "dùng thảo dược uống dài ngày mà không hỏi thầy thuốc.",
 ["Đông y quan niệm \"phát vi huyết chi dư\" – tóc phản ánh khí huyết; Tây y nhìn vào nang tóc, nội tiết, dinh dưỡng, di truyền. Cả hai đều coi trọng ăn uống, giấc ngủ, tinh thần.",
  "Lưu ý: hà thủ ô đã có nhiều báo cáo về tổn thương gan khi dùng đường uống; cơ quan quản lý dược một số nước đã đưa ra cảnh báo."],
 ["Ngủ đủ, ăn đủ, vận động, giảm căng thẳng – điểm chung của cả hai nền y học","Không tự sắc uống thảo dược dài ngày","Hỏi bác sĩ, lương y có chuyên môn trước khi dùng"],
 "kết hợp lối sống lành mạnh; dùng thảo dược đường uống cần có chỉ định và theo dõi.",
 "Hà thủ ô đường uống đã có báo cáo gây tổn thương gan – không tự dùng dài ngày.",
 "LiverTox (NIH) – Fo-Ti (Polygonum multiflorum); y văn cổ truyền","#DongTayY")

a(28,2,LR,"leaf","Nhìn lại tuần 4: dân gian, khoa học và phục hồi",
 "Bốn tuần rồi – bạn đã chọn được cách chăm tóc phù hợp với mình chưa?",None,None,None,None,
 "chọn 1 phương pháp dân gian bạn thích và áp dụng đúng cách: sạch, mới, pha loãng, thử trước.",
 "Dân gian và khoa học không đối lập – miễn là đúng cách và an toàn.",
 "Tổng hợp các bài ngày 22–28","#NhinLaiTuan4",
 R=["Nước gội thảo dược tự nấu: dùng trong ngày","Nước vo gạo: dùng mới, không ủ lên men lâu","Tinh dầu hương thảo: có nghiên cứu ban đầu, luôn pha loãng 1–2%","Dầu dừa trước gội giúp giảm mất protein","Dầu dưỡng cho ngọn tóc, không cho da đầu có gàu","Giảm nhiệt, không kẹp khi tóc ướt","Không làm nhiều dịch vụ hóa chất cùng lúc","Ngọn chẻ: tỉa định kỳ","Quá liều vitamin A, selen có thể gây rụng tóc"])

a(29,1,L5,"follicle","Buộc tóc quá chặt mỗi ngày có thể gây rụng tóc vùng thái dương",
 "Chân tóc thái dương thưa dần – có liên quan đến kiểu buộc tóc mỗi ngày?",
 ["Buộc đuôi ngựa chặt, búi cao mỗi ngày","Đau chân tóc khi tháo dây buộc","Tóc mai, thái dương thưa dần"],
 "buộc thật chặt để gọn, nối tóc, tết chặt.",
 ["Viện Da liễu Hoa Kỳ gọi đây là rụng tóc do co kéo (traction alopecia): kéo căng kéo dài làm tổn thương nang tóc.",
  "Phát hiện sớm và thay đổi kiểu tóc thì tóc thường mọc lại; để lâu có thể gây rụng vĩnh viễn."],
 ["Buộc lỏng, đổi vị trí buộc mỗi ngày","Dùng dây buộc vải mềm, không có khớp kim loại","Không ngủ với tóc buộc chặt"],
 "nếu thấy đau, căng chân tóc khi buộc, đó là dấu hiệu cần nới lỏng ngay.",
 "Buộc tóc quá chặt lâu ngày có thể gây rụng tóc do co kéo.",
 f"{AAD} – Hairstyles that pull can cause hair loss","#BuocTocDungCach")

a(29,2,L5,"moon","Ngủ cũng là chăm tóc: gối, tư thế và ma sát",
 "Sáng dậy tóc rối, xơ – có phải do cách bạn ngủ?",
 ["Ngủ với tóc xõa rối trên gối","Vỏ gối thô ráp, ít giặt","Sáng nào cũng mất thời gian gỡ rối"],
 "chải mạnh mỗi sáng để gỡ rối.",
 ["Cọ xát giữa tóc và gối suốt đêm có thể làm bong lớp vảy, gây rối và gãy, nhất là ở tóc dài, tóc đã hư.",
  "Vỏ gối bẩn tích tụ dầu, bụi, tế bào chết – có thể ảnh hưởng da đầu và da mặt."],
 ["Tết lỏng hoặc búi lỏng tóc dài trước khi ngủ","Dùng vỏ gối mềm, mịn; giặt hằng tuần","Đảm bảo tóc khô trước khi ngủ"],
 "giảm ma sát khi ngủ là thói quen nhỏ giúp ngọn tóc bớt hư.",
 "Tết lỏng tóc trước khi ngủ giúp giảm rối và gãy do cọ xát với gối.",
 "Tài liệu khoa học tóc về hư tổn do ma sát","#NguDungCach")

a(30,1,L5,"bottle","Checklist chăm tóc tại nhà: 12 thói quen đáng giữ",
 "30 ngày – lưu lại checklist này để chăm tóc đúng cả năm?",
 ["Có quá nhiều lời khuyên, không biết bắt đầu từ đâu","Hay quên các bước","Muốn một bản tóm tắt dễ làm"],
 "làm theo từng lời khuyên rời rạc trên mạng.",
 ["Chăm tóc tại nhà hiệu quả nhất khi hiểu sợi tóc, giữ da đầu khỏe, đọc nhãn trước khi chọn và nhẹ tay mỗi ngày.",
  "Thay đổi nhỏ nhưng đều đặn thường quan trọng hơn sản phẩm đắt tiền."],
 ["Da đầu: gội theo nhu cầu, massage bằng đầu ngón tay, sấy khô trước khi ngủ","Sợi tóc: dầu xả mỗi lần gội, giảm nhiệt, buộc lỏng, tỉa ngọn chẻ","Từ bên trong: ăn đủ đạm, rau, sắt; ngủ đủ; khám khi rụng bất thường"],
 "lưu lại checklist, áp dụng từng tuần một thói quen.",
 "Thay đổi nhỏ nhưng đều đặn quan trọng hơn sản phẩm đắt tiền.",
 "Tổng hợp chuỗi 30 ngày Chăm sóc tóc tại nhà","#ChecklistChamToc")

a(30,2,LR,"hair","Khép lại 30 ngày: hiểu tóc để tự chăm tóc",
 "30 ngày – bạn đã hiểu mái tóc của mình hơn chưa?",None,None,None,None,
 "tháng sau, trang sẽ đi sâu hơn vào từng vấn đề: tóc rụng, gàu, tóc hư sau hóa chất – theo dõi trang để không bỏ lỡ nhé.",
 "Hiểu tóc là bước đầu tiên để tự chăm tóc đúng cách tại nhà.",
 "Tổng hợp chuỗi 30 ngày Chăm sóc tóc tại nhà","#HieuTocTuChamToc",
 R=["Tuần 1 – Hiểu sợi tóc: 3 lớp, chu kỳ mọc, màu tóc, tóc mảnh – thưa","Tuần 2 – Hiểu da đầu: pH, bã nhờn, gàu, sấy, gội đúng cách","Tuần 3 – Đọc nhãn: chất tạo bọt, sulfate, silicone, chất bảo quản, hương liệu, protein thủy phân","Tuần 4 – Dân gian & khoa học: bồ kết, nước vo gạo, tinh dầu, dầu dừa, hư tổn và phục hồi","Điều quan trọng nhất: nhẹ tay, đều đặn, và đi khám khi tóc rụng bất thường"])

if __name__=="__main__":
    from datetime import date
    out=build("TOC",date(2026,12,3),X,"💆‍♀️ CHĂM SÓC TÓC TẠI NHÀ",
      "💚 Theo dõi trang Chăm sóc tóc tại nhà để hiểu sâu hơn về tóc và da đầu mỗi ngày. Lưu bài lại để áp dụng, và bình luận kể tóc bạn đang gặp vấn đề gì nhé!",
      "Bài viết chia sẻ kiến thức tham khảo, không thay thế chẩn đoán và tư vấn của bác sĩ da liễu.",
      ["#ChamSocTocTaiNha","#HieuVeToc"],"toc.json")
    print(len(out))
