"""Hand-checked content: contents list, captions, tables and corrections. Keys are PDF page numbers."""
BOOK = 'Lương Định Của – Nhà nông học vì dân, vì nước'

# (page, title, author, footnote star on: '' none / 't' title / 'a' author(s))
PART1 = (8, 'Phần I', 'Một số công trình của Bác sĩ Nông học Lương Định Của')
PART2 = (87, 'Phần II', 'Bác sĩ Nông học Lương Định Của sống mãi trong lòng nhân dân Việt Nam')
ARTICLES = [
 (9, 'Làm tốt vụ đông - xuân - Độ đồng đều - Một nhân tố quyết định năng suất cao trên diện tích rộng', '', ''),
 (14, 'Để đạt trên 5 tấn thóc trở lên một hécta một năm trên diện tích rộng', '', ''),
 (89, 'Lương Định Của - Nhà nông học vì dân, vì nước', 'Võ Minh Chiến', 'a'),
 (98, 'Lương Định Của với sản xuất nông nghiệp Hải Dương những năm 1966 - 1975', 'Ban Tuyên giáo Tỉnh ủy Hải Dương', ''),
 (106, 'Lương Định Của - Người đặt nền móng cho nền nông nghiệp Việt Nam hiện đại và nghề lúa Việt Nam', 'Ban Tuyên giáo Tỉnh ủy Đắk Nông', ''),
 (113, 'Bác sĩ Nông học Lương Định Của - Một người yêu nước nhiệt tâm, một nhà khoa học chân chính, một cán bộ gương mẫu, một người bạn chân tình', 'Nguyễn Đăng', 'a'),
 (124, 'Bác sĩ Nông học Lương Định Của - Nhà khoa học của nông dân', 'GS. TS. Ngô Thế Dân', 'a'),
 (130, 'Nhà nông học Lương Định Của', 'GS.VS. Vũ Tuyên Hoàng', 'a'),
 (136, 'Kỹ thuật liên hoàn canh tác lúa của Bác sĩ Nông học Lương Định Của', 'GS.TS. Nguyễn Văn Luật', 'a'),
 (140, 'Lương Định Của - Đời thường nhà khoa học', 'Phan Quang', 't'),
 (169, 'Kể chuyện những ngày mới vào nghề', 'AHLĐ. NGND. PGS. TS. Nguyễn Thị Trâm', 'a'),
 (182, 'Nhà bác học với giấc mơ nông dân Việt Nam sánh cùng nông dân Nhật Bản', 'Nguyễn Quốc Tuấn', 'a'),
 (191, 'Tưởng nhớ Giáo sư Lương Định Của - Người con anh hùng của Sóc Trăng', 'TS. Lê Hưng Quốc', 'a'),
 (195, 'Sự vĩ đại của những điều giản dị', 'GS. TS. NGƯT. Nguyễn Viết Tùng', 'a'),
 (211, 'Bác sĩ Nông học Lương Định Của với ngành nông nghiệp Việt Nam', 'TS. Phạm Văn Ro', 'a'),
 (257, 'Những kỷ niệm không thể nào quên', 'TS. Bùi Thị Xô', 'a'),
 (265, 'Nhớ về người thầy kính yêu', 'Kỹ sư Nguyễn Thanh Trung', 'a'),
 (279, 'Nhà bác học của nông dân', 'Lê Đảnh', 'a'),
 (286, 'Những hiểu biết về Bác sĩ Nông học Lương Định Của', 'Nguyễn Văn Loãn', 'a'),
 (292, 'Lương Định Của với Thanh Hóa', 'Lê Xuân Kỳ', 'a'),
 (304, 'Bác sĩ Nông học Lương Định Của - Nhà khoa học vì nước, vì dân', 'Nguyễn Đăng Lâm', 'a'),
 (311, 'Bác sĩ Nông học Lương Định Của - Một người yêu nước thương dân, một nhân cách lớn', 'GS.TS. Đỗ Thanh Bình; TS. Nguyễn Thu Hiền', 'a'),
 (329, 'Cống hiến lớn lao của Bác sĩ Nông học Lương Định Của đối với ngành nông nghiệp', 'PGS.TS. Nguyễn Thị Thanh', 'a'),
 (339, 'Lương Định Của - Nhà nông học yêu dân, yêu nước', 'TS. Nguyễn Linh; Trần Thị Hồng Hạnh', 'a'),
 (349, 'Bác sĩ Nông học Lương Định Của - Một trí thức của nhân dân, vì nhân dân', 'TS. Lê Nhị Hòa', 'a'),
 (361, 'Ý chí của một nhà khoa học chân chính và sự trở về với cách mạng, phục vụ nhân dân', 'TS. Trần Thị Nhẫn', 'a'),
 (372, 'Từ một nhân cách lớn Bác sĩ Nông học Lương Định Của suy nghĩ về vai trò trí thức hiện nay', 'TS. Trịnh Thị Hồng Hạnh', 'a'),
 (381, 'Lương Định Của - Nhà khoa học lớn với cách mạng Việt Nam', 'ThS. Vũ Trọng Hùng', 'a'),
 (389, 'Từ cuộc đời Bác sĩ Nông học Lương Định Của nghĩ về hình mẫu nhà khoa học nông nghiệp trẻ ngày nay', 'Nguyễn Quang Trung', '1'),
 (400, 'Lương Định Của - Nhà khoa học yêu nước, thương dân', 'ThS. Trần Thị Hợi', 'a'),
 (409, 'Lương Định Của - Nhà trí thức lớn dấn thân vì đại nghĩa', 'Nguyễn Văn Vỹ; ThS. Trần Thị Thúy', 'a'),
 (414, 'Bác sĩ Nông học Lương Định Của làm gì cũng nghĩ đến dân', 'Phương Hạnh', 'a'),
 (422, 'Một nhà cải tạo giống cây trồng: Bác sĩ Nông học Lương Định Của', 'Văn Trọng', 'a'),
 (427, 'Lương Định Của - Nhà bác học của nông dân', 'Minh Chuyên', 'a'),
 (446, 'Bác sĩ Nông học Lương Định Của - Bậc đại trí thức của dân tộc Việt Nam vươn tầm quốc tế', 'TS. Phạm Văn Búa', 'a'),
 (454, 'Người cộng sự xuất sắc của Giáo sư Hitoshi Kihara', '', 't'),
 (457, 'Những kỷ niệm về Bác sĩ Nông học Lương Định Của', 'Yasou Ohta', 't'),
 (464, 'Dấu ấn Lương Định Của trong các giống cây trồng', '', 't'),
 (466, 'Nhân cách văn hóa Nam Bộ - Bác sĩ Nông học Lương Định Của', 'ThS. Võ Thành Hùng', 'a'),
 (484, 'Long Phú với những việc làm tri ân Lương Định Của', 'Thạch Thal', 'a'),
 (494, 'Noi gương Bác sĩ Nông học Lương Định Của trong chọn tạo và phát triển giống lúa thơm', 'TS. Trần Tấn Phương', 'a'),
 (506, 'Bác sĩ Nông học Lương Định Của - Nhà khoa học đầu đàn của ngành nông nghiệp Việt Nam', 'Trịnh Công Lý', 'a'),
 (511, 'Lương Định Của - Nhà trí thức cao cả (1920 - 1975)', 'Nguyễn Tấn Vĩnh', 'a'),
 (518, 'Những phẩm chất ưu tú của nhà khoa học Lương Định Của - Người con ưu tú của vùng đất Sóc Trăng', 'ThS. Tiền Văn Triệu', 'a'),
 (526, 'Anh hùng lao động của ngành nông nghiệp Việt Nam - Bác sĩ Nông học Lương Định Của', 'Bùi Thị Thu Trang', 'a'),
 (551, 'Cội nguồn của một nhà khoa học', 'Hồ Trung Chính', 't'),
 (558, 'Bác sĩ Nông học Lương Định Của - Trí thức tiêu biểu của thời đại Hồ Chí Minh', '', 't'),
 (564, 'Người con của đất', 'Hồ Trung Chính', 't'),
]
SUBS = {
 14: [(15, 'I. Khó khăn, thuận lợi và khả năng của nền sản xuất nông nghiệp ở miền Bắc nước ta'),
      (23, 'II. Tính chất kịp thời, toàn diện, cụ thể và vững chắc trong sản xuất nông nghiệp'),
      (28, 'III. Mấy vấn đề cần chú ý để thực hiện thâm canh tăng năng suất'),
      (53, 'IV. Làm thế nào để đạt trên 5 tấn thóc/ha/năm'),
      (71, 'V. Làm thế nào để đạt trên 5 tấn thóc/ha/năm trên diện tích rộng')],
 211: [(212, 'I. Tình trạng sản xuất nông nghiệp của miền Bắc nước ta'), (215, 'II. Một số kỷ niệm không quên'),
       (218, 'III. Rèn luyện cán bộ và đào tạo công nhân kỹ thuật'), (233, 'IV. Chiến lược tạo chọn giống lúa cho các tỉnh phía Bắc'),
       (247, 'V. Đưa học thuyết di truyền Menđen vào công tác tạo, chọn giống'),
       (248, 'VI. Sự thành lập Viện Nghiên cứu lúa đồng bằng sông Cửu Long'), (255, 'VII. Sự tri ân của các thế hệ hậu duệ trong nghề')],
 257: [(258, 'I. Những công trình nghiên cứu khoa học'), (260, 'II. Nhà khoa học - Anh hùng Lao động đạo đức sáng ngời')],
}
# which contents entries each printed contents page carries
TOC_PAGES = {569: (0, 107), 570: (113, 258), 571: (265, 373), 572: (381, 467), 573: (484, 565)}

FIGS = {
 6: ['Chủ tịch Hồ Chí Minh gặp mặt các anh hùng và chiến sĩ thi đua tại Đại hội Anh hùng và chiến sĩ thi đua chống Mỹ, cứu nước (1966) (Bác sĩ Nông học Lương Định Của đứng bên trong)'],
 7: ['Bằng khen Anh hùng Lao động tặng Lương Định Của'],
 531: ['Giấy chứng nhận Đại biểu Quốc hội của Lương Định Của (1975)'],
 532: ['Lương Định Của lúc 17 tuổi', 'Lương Định Của trong thời gian học ở Hồng Kông'],
 533: ['Lương Định Của trong thời gian học tập tại Nhật Bản', 'Lương Định Của cùng thầy Kihara (người đứng hàng đầu thứ ba từ trái sang) và đồng nghiệp tại Kyoto (1950)'],
 534: ['Bác sĩ Nông học Lương Định Của (thứ hai từ phải sang) với đoàn chuyên gia Liên Xô, Trung Quốc, Cộng hòa dân chủ Đức, đang công tác tại Trường Đại học Nông Lâm (1957)'],
 535: ['Bác sĩ Nông học Lương Định Của cùng bốn người con tại Học viện Nông Lâm (1958)', 'Bà Nakamura Nobuko cùng bốn người con tại Công viên Thống Nhất, Hà Nội (1960)'],
 536: ['Gia đình Bác sĩ Nông học Lương Định Của tại Học viện Nông Lâm (1960)'],
 537: ['Thủ tướng Phạm Văn Đồng cùng Bác sĩ Nông học Lương Định Của (người đội mũ) thăm ruộng thí nghiệm giống lúa mới (1960)'],
 538: ['Bác sĩ Nông học Lương Định Của giới thiệu ruộng lúa “Nông Nghiệp 1” với Đoàn đại biểu Triều Tiên sang dự Quốc khánh nước Việt Nam Dân chủ Cộng hòa (tháng 9-1960)'],
 539: ['Bác sĩ Nông học Lương Định Của cùng Đoàn nghiên cứu Việt Nam tại Nhật Bản (1962)', 'Bác sĩ Nông học Lương Định Của trong chuyến công tác tại Nhật Bản (1962)'],
 540: ['Bác sĩ Nông học Lương Định Của cùng Việt kiều tại Nhật Bản (1962)', 'Bác sĩ Nông học Lương Định Của nói chuyện với sinh viên Nhật Bản trong chuyến công tác tại Nhật Bản (1962)'],
 541: ['Phóng viên Đài Truyền hình Nhật Bản phỏng vấn Bác sĩ Nông học Lương Định Của và Đoàn nghiên cứu Việt Nam tại Nhật Bản (3-6-1962)', 'Lương Định Của về thăm gia đình bên vợ tại Nhật Bản (mẹ vợ, vợ chồng hai người chị vợ) (1962)'],
 542: ['Đại tướng Nguyễn Chí Thanh – Trưởng ban Nông nghiệp Trung ương và Bác sĩ Nông học Lương Định Của chụp ảnh lưu niệm tại Hợp tác xã Đông Phương Hồng, huyện Thọ Xuân, tỉnh Thanh Hóa (1963)'],
 543: ['', 'Bác sĩ Nông học Lương Định Của trong chuyến công tác tại Nhật Bản (1965)'],
 544: ['Bác sĩ Nông học Lương Định Của gặp bà con Việt kiều tại Nhật Bản (1965)', 'Bác sĩ Nông học Lương Định Của gặp mẹ vợ tại Tokyo (1965)'],
 545: ['Bác sĩ Nông học Lương Định Của cùng đồng chí Lê Quý Quỳnh - Bí thư Tỉnh ủy Hải Hưng và đồng chí Nguyễn Hoài Bắc - Chủ tịch Ủy ban hành chính tỉnh (1969)', 'Bác sĩ Nông học Lương Định Của cùng gia đình Luật sư Trịnh Đình Thảo tại Viện Cây lương thực và Cây thực phẩm (1974)'],
 546: ['Bác sĩ Nông học Lương Định Của trong phòng thí nghiệm', 'Niềm vui lai tạo thành công giống lúa Nông Nghiệp 1'],
 547: ['Bác sĩ Nông học Lương Định Của hướng dẫn nông dân thâm canh lúa'],
 548: ['Bác sĩ Nông học Lương Định Của có mặt tại Sài Gòn ngày 3-5-1975', 'Bác sĩ Nông học Lương Định Của về thăm quê hương Long Phú - Sóc Trăng sau ngày miền Nam hoàn toàn giải phóng'],
 549: ['Thủ tướng Phạm Văn Đồng đến viếng và chia buồn cùng bà Nakamura Nobuko và gia đình Bác sĩ Nông học Lương Định Của (ngày 29-12-1975)'],
 550: ['Đoàn đại biểu Nhật Bản viếng mộ Bác sĩ Nông học Lương Định Của tại Nghĩa trang Văn Điển - Hà Nội'],
}

def table(head, rows, cls=''):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table{" class=" + cls if cls else ""}><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

steps = lambda s: '<br>'.join('- ' + x for x in s.split('|'))
WORK = ['TT', 'KHÂU CANH TÁC', 'CÔNG VIỆC ĐỒNG ÁNG']
Y = 1700 / 900          # table positions below were read off a 900px-wide page
# page: [(top, bottom, html)] — OCR lines between top and bottom are replaced by the table
TABLES = {
 32: [(150 * 1700 / 950, 715 * 1700 / 950, table(['Công thức tăng vụ \\ Tháng', *'11 12 1 2 3 4 5 6 7 8 9 10 11 12'.split()],
      [[r] + [''] * 14 for r in ['Lúa chiêm + Lúa mùa', 'Lúa chiêm + Điền thanh + Lúa mùa', 'Lúa chiêm + Mạ mùa + Lúa mùa', 'Mạ chiêm + Lúa chiêm + Lúa mùa sớm',
       'Khoai lang + Lúa thu + Lúa vụ 3', 'Khoai lang + Lúa xuân + Lúa mùa sớm', 'Khoai lang + Mạ mùa + Lúa mùa', 'Bèo dâu + Lúa xuân + Lúa mùa sớm', 'Bông + Lúa mùa sớm']], 'g'))],
 53: [(742 * Y, 925 * Y, table(WORK, [['1', 'Chuẩn bị ruộng mạ', steps('Cày, bừa|Tưới nước|Củng cố bờ|Bón lót|Lên luống')]]))],
 54: [(110 * Y, 920 * Y, table(WORK, [['2', 'Ươm mạ', steps('Chọn lọc hạt giống|Xử lý hạt giống|Ngâm ủ hạt giống|Gieo|Phòng trừ sâu bệnh|Chăm sóc, bón thúc')],
      ['3', 'Chuẩn bị đất cấy', steps('Tưới nước|Cày, bừa|Củng cố bờ|Bón phân lót')], ['4', 'Cấy', steps('Nhổ mạ, bỏ mạ|Cấy|Dặm cây chết')],
      ['5', 'Chăm bón', steps('Bón thúc|Làm cỏ sục bùn')], ['6', 'Điều hòa nước', steps('Tu sửa bờ|Tưới, tháo nước')],
      ['7', 'Phòng trừ sâu bệnh', steps('Vệ sinh ruộng mạ, bờ|Phun thuốc, bẫy bướm')], ['8', 'Thu hoạch', steps('Gặt|Vận chuyển|Đập, tuốt|Phơi, quạt')]]))],
 63: [(140 * Y, 535 * Y, table(['Thời gian sinh trưởng (từ khi gieo đến lúc thu hoạch của giống lúa)', 'Tuổi mạ và số ngày cấy trong mỗi đợt gieo', 'Giống lúa'],
      [['92-95 ngày', '18 19', 'Giống Nông Nghiệp 1, Nam Ninh'], ['100-110 ngày', '20 21', 'Giống 127'], ['120-130 ngày', '22 23 24', 'Giống Chiêm Trăng'],
       ['130-140 ngày', '25 26 27 28', 'Giống mố, giống lốc'], ['140-150 ngày', '30 31 32 33 34', 'Giống Mộc Tuyền, Di Hương'], ['150-170 ngày', '35 36 37 38 39', 'Giống 813, 828,...']]))],
 76: [(478 * Y, 915 * Y, table(['Thời gian', 'Công việc phải làm'], [['20-8 – 10-9', '- Gỡ dây khoai lang giống đông xuân - bắt đầu ươm bèo hoa dâu đông xuân'], ['1-10 – 20-10', '- Chuẩn bị đất mạ chiêm'],
      ['25-10 – 30-11', '- Gieo mạ chiêm'], ['10-12 – 10-1', '- Trồng khoai lang đông xuân; trồng ngô đông xuân'], ['20-1 – 31-1', '- Cấy lúa chiêm'], ['6-1 – 21-1', '- Gieo mạ lúa xuân'],
      ['1-2 – 15-2', '- Gieo điền thanh làm phân (ở ruộng mạ chiêm)'], ['1-2 – 28-2', '- Gieo lạc đông xuân; trồng khoai lang mùa'], ['10-2 – 28-2', '- Cấy lúa xuân'],
      ['15-2 – 15-3', '- Làm cỏ bón thúc lúa chiêm; gieo điền thanh nhân giống'], ['1-3 – 20-3', '- Vét ao lấy bùn bón ruộng; tu sửa ao để nuôi cá']]))],
 77: [(105 * Y, 412 * Y, table(['Thời gian', 'Công việc phải làm'], [['17-4 – 1-5', '- Gieo mạ thu'], ['20-4 – 10-5', '- Gieo mạ điền thanh để cấy trên chân ruộng mùa; chuẩn bị đất mạ mùa; thu hoạch khoai lang đông xuân'],
      ['5-5 – 20-5', '- Cấy lúa thu'], ['20-5 – 25-6', '- Gieo mạ mùa'], ['25-6 – 5-7', '- Gieo mạ lúa vụ ba'], ['20-6 – 31-7', '- Cấy lúa mùa'], ['5-8 – 20-8', '- Cấy lúa vụ ba']]))],
 78: [(832 * Y, 930 * Y, table(['Thời gian', 'Công việc cần làm'], [['1-8 – 31-8', 'Xây dựng chế độ sản xuất, quy trình sản xuất và tiêu chuẩn kỹ thuật lịch công tác đồng áng']]))],
 79: [(100 * Y, 435 * Y, table(['Thời gian', 'Công việc cần làm'], [['5-9 – 15-9', 'Chuẩn bị thu hoạch lúa mùa'], ['15-9 – 25-9', 'Chuẩn bị vụ đông xuân'], ['1-12 – 10-12', 'Chuẩn bị trồng khoai, rau, cấy chiêm'],
      ['10-12 – 20-12', 'Chuẩn bị vụ lúa xuân'], ['5-1 – 15-1', 'Chuẩn bị vụ khoai mùa, ngô và vụ lạc đông xuân'], ['25-3 – 5-4', 'Chuẩn bị vụ lúa thu'], ['10-4 – 20-4', 'Chuẩn bị vụ lúa mùa'],
      ['10-5 – 20-5', 'Chuẩn bị thu hoạch lúa chiêm'], ['1-6 – 10-6', 'Chuẩn bị cấy mùa; chuẩn bị vụ lúa ba']]))],
 102: [(492 * Y, 662 * Y, table(['Loại hình \\ Năm', *'1968 1969 1970 1973 1974 1975'.split()], [['Diện tích (ha)', *'245.629 262.823 251.258 257.411 264.320 270.520'.split()], ['Sản lượng (tấn)', *'425.431 492.188 567.926 670.340 702.900 715.552'.split()]], 'g'))],
 103: [(392 * Y, 602 * Y, table(['Loại hình \\ Năm', *'1968 1969 1970 1973 1974 1975'.split()], [['Diện tích (ha)', *'218.852 226.000 231.876 218.006 231.428 237.562'.split()], ['Sản lượng (tấn)', *'385.704 440.668 516.000 652.450 679.212 708.430'.split()]], 'g'))],
 104: [(168 * Y, 352 * Y, table(['Loại hình \\ Năm', *'1966 1967 1972 1973 1974'.split()], [['Diện tích (ha)', *'6315 6359 6750 6775 7113'.split()], ['Sản lượng (tấn)', *'18827 35079 44554 44220 53438'.split()]], 'g'))],
 105: [(156 * Y, 300 * Y, table(['Loại hình \\ Năm', *'1967 1968 1972 1973 1974'.split()], [['Gia Lộc (tấn/ha)', '5', '5,5', '6,6', '6,6', '7,7'], ['Hải Hưng (tấn/ha)', '4,8', '4,9', '5,5', '5,7', '6']], 'g'))],
}

# corrections that hold everywhere: (regex, replacement)
FIX = [
 (r'(\d)- (?=\d)', r'\1-'), (r'go\.jp/ article', 'go.jp/article'), (r'pham-ky- niem', 'pham-ky-niem'),
 (r'(?<![^\W\d_])ðð(?![^\W\d_])', '55'), (r'ð(?=[\d-])|(?<=\d)ð|(?<=[ (])ð(?=[ .,)])', '5'), (r'\bõ (?=vụ)', '5 '), (r'Ÿ', 'Y'),
 (r'(?<=[ "(])u(?=(ĩnh|iễn|ới|ui|ườn|ạn|ững|à)\b)', 'v'), (r'\buẫn\b', 'vẫn'), (r'\bu(?=ĩnh\b|iễn\b)', 'v'),
 (r'(?<=\d)m[\'’”"*?°ˆẾ](?=[ /.,)]|$)', 'm²'), (r'(?<=/)m[\'’”"*?°ˆ](?=[ /.,)]|$)', 'm²'), (r'(\d)m\?\)', r'\1m²)'),
 (r'\((87|B7|8T)\)', '(BT)'), (r'\bNGUYÊN(?= (VĂN|THỊ|QU|TH|LINH|VIẾT|ĐĂNG|TẤN|THU))', 'NGUYỄN'), (r'\btỉnh ly\b', 'tỉnh lỵ'),
 (r'\bG8\.', 'GS.'), (r'\bPG8\.', 'PGS.'), (r'\bT8\.', 'TS.'), (r'\(TRRI', '(IRRI'), (r'\bTR8\b', 'IR8'), (r'\bNNI1\b', 'NN1'), (r'NN\]', 'NN1'),
 (r'\(K,SO,\)', '(K₂SO₄)'), (r'lưu huỳnh \(\)', 'lưu huỳnh (S)'), (r'lọctừ', 'lọc từ'), (r'nghiêp', 'nghiệp'), (r'\bSdd\b', 'Sđd'), (r'\bUơm\b', 'Ươm'),
 (r'Của¿‚¿dưa', 'Của", "dưa'), (r'Phát mình của', 'Phát minh của'), (r'II, II, TV, V', 'II, III, IV, V'), (r'\.\'ải Dương', 'Hải Dương'), (r'\bĐáng bộ', 'Đảng bộ'),
 (r'làm có (?=(sục|đúng|bón|vun|lúa|đợt|cải)\b)', 'làm cỏ '), (r'cấy thắng hàng', 'cấy thẳng hàng'), (r'nhiều kiên nhấn', 'nhiều kiên nhẫn'), (r'gặp gõ', 'gặp gỡ'),
 (r'lượng đinh dưỡng', 'lượng dinh dưỡng'), (r'được ấp dụng', 'được áp dụng'), (r'quyết định hãng trở', 'quyết định hẵng trở'), (r'Trớ trêu', 'Trớ trêu'),
 (r'tiết biệm', 'tiết kiệm'), (r'lý luận hết hợp', 'lý luận kết hợp'), (r'\(ai giữa', '(lai giữa'), (r'Văn hiện Hội nghị', 'Văn kiện Hội nghị'), (r'giản dị, hiển hoà', 'giản dị, hiền hoà'),
 (r'nơi phần hoa', 'nơi phồn hoa'), (r'cháy bỏng, nông nàn', 'cháy bỏng, nồng nàn'), (r'\brổi sau trở', 'rồi sau trở'), (r'Ông đặn học trò', 'Ông dặn học trò'), (r'đèo mớ rau', 'đèo mớ rau'),
 (r'anh nói đối\.', 'anh nói dối.'), (r'Anh nói đối\.', 'Anh nói dối.'), (r'tìm tồi\b', 'tìm tòi'), (r'ngõ ngàng', 'ngỡ ngàng'), (r'Giáo sự Tôn', 'Giáo sư Tôn'), (r'thành đô, vần chăm', 'thành đô, vẫn chăm'),
 (r'không cần điêm\.', 'không cần diêm.'), (r'không lần hạt đỏ', 'không lẫn hạt đỏ'), (r'chân trên nên đất', 'chân trên nền đất'), (r'mệt mỏi, ê ẩm', 'mệt mỏi, ê ẩm'), (r'hụt hãng', 'hụt hẫng'),
 (r'hết những tinh anh', 'hết những tinh anh'), (r'len từng thôn', 'lên từng thôn'), (r'khô cằn chồi chắc rắn', 'khô cằn chồi chắc rắn'), (r'tỉnh thần', 'tinh thần'), (r'NÊN NÔNG NGHIỆP', 'NỀN NÔNG NGHIỆP'),
 (r'\bIL NHÀ KHOA', 'II. NHÀ KHOA'), (r'^œ\)', 'a)'), (r'\b6đổi\b', 'đổi'), (r'Đu đủ ông', 'Đu đủ ông'), (r'"Ðu', '"Đu'), (r'Ð', 'Đ'), (r'\s+([,;:!?])(?=\s|$)', r'\1'),
]
# page: {wrong: right}
PATCH = {
 393: {'phù hợp trí thức': 'phù hợp tri thức'}, 28: {'II. MẤY VẤN ĐỀ': 'III. MẤY VẤN ĐỀ'}, 218: {'II. BÁC SĨ': 'III. BÁC SĨ'}, 20: {' òn x': ''}, 173: {'Việt nhận ngũ': 'Việt nhập ngũ'},
}
# footnote marks the vote could not place: page: [(text just before the mark, mark)]
MARKS = {
 98: [('tỉnh Hải Hưng', '*')], 102: [('tỉnh Hải Hưng', '1'), ('Đảng bộ tỉnh Hải Dương', '2')], 103: [('Đảng bộ tỉnh Hải Dương', '1')], 104: [('Đảng bộ huyện Gia Lộc', '1')], 107: [('tỉnh Sóc Trăng', '*')],
 260: [('200 - 300 em', '1')], 392: [('đáng kể', '1')], 404: [('ổn định..."', '1')], 419: [('Long', '1')], 558: [('dân tộc nào"', '1')],
 317: [('vợ chồng Lương Định Của', '1')], 331: [('thời gian 1941-1948', '1')], 354: [('Chủ tịch Hồ Chí Minh', '1', -1)], 355: [('toàn diện"', '1'), ('nước nhà"', '2'), ('quốc phòng"', '3')],
 383: [('(1888', '1')], 386: [('tập kết ra miền Bắc', '1'), ('tưng bừng', '2')], 391: [('tăng năng suất"', '1')], 393: [('cạnh tranh cao"', '1'), ('vững"', '2'), ('ta thịnh"', '3')],
 395: [('(sub-assistant)"', '1')], 408: [('xã hội chủ nghĩa', '1')], 512: [('hạng hai..."', '1'), ('du học ở Nhật', '2')],
}
COLOPHON = '''<p class=m>Chịu trách nhiệm xuất bản<br>Q. GIÁM ĐỐC - TỔNG BIÊN TẬP<br>TS. HOÀNG PHONG HÀ</p><p class=m>Chịu trách nhiệm nội dung<br>ỦY VIÊN HỘI ĐỒNG BIÊN TẬP - XUẤT BẢN<br>ThS. NGUYỄN MINH</p>
<table class=x><tbody><tr><td>Biên tập nội dung:</td><td>ThS. NGUYỄN QUỲNH MAI<br>NGUYỄN VIỆT THANH<br>ThS. LÊ THỊ THU MAI</td></tr><tr><td>Trình bày bìa:</td><td>PHẠM THÚY LIỄU</td></tr><tr><td>Chế bản vi tính:</td><td>NGUYỄN THỊ HẰNG</td></tr><tr><td>Sửa bản in:</td><td>PHÒNG BIÊN TẬP KỸ THUẬT</td></tr><tr><td>Đọc sách mẫu:</td><td>QUỲNH MAI</td></tr></tbody></table>
<p class=m>In 1380 cuốn khổ 16x24cm tại Công ty CP in Sách Việt Nam<br>22B Hai Bà Trưng, Hoàn Kiếm, Hà Nội<br>Đăng ký KHXB số: 2129-2014/CXB/3-108/CTQG<br>Quyết định xuất bản số: 5042-QĐ/NXBCTQG cấp ngày 28/10/2014<br>In xong và nộp lưu chiểu tháng 10 năm 2014<br>Mã số ISBN: 978-604-57-1165-1</p>'''

# index terms: {group: [(label, regex or None for the label itself)]}; people are also collected automatically
INDEX = {
 'Nhân vật': [('Hồ Chí Minh', r'Chủ tịch Hồ Chí Minh|Bác Hồ'), ('Nakamura Nobuko', r'N[oa]buko'), ('Kihara, Hitoshi', 'Kihara'), ('Menđen', 'Men[đd]en'), ('Mítsurin', None), ('Lưxencô', r'Lư[xsc]encô'), ('Yasou Ohta', 'Ohta'), ('Kazami', None), ('Đácuyn', None)],
 'Địa danh': [('Sóc Trăng', None), ('Đại Ngãi', None), ('Long Phú', None), ('Kế Sách', None), ('Hải Dương', None), ('Hải Hưng', None), ('Gia Lộc', None), ('Thanh Hóa', 'Thanh H(óa|oá)'), ('Thọ Xuân', None), ('Văn Điển', None), ('Sầm Sơn', None), ('Cà Mau', None), ('Cần Thơ', None), ('Sài Gòn', None), ('Hồng Kông', None), ('Thượng Hải', None), ('Kyoto', None), ('Tokyo', None), ('Đồng bằng sông Cửu Long', '[Đđ]ồng bằng sông Cửu Long')],
 'Trường, viện, tổ chức': [('Viện Cây lương thực và Cây thực phẩm', 'Cây lương thực và Cây thực phẩm'), ('Viện Khảo cứu Nông Lâm', 'Khảo cứu Nông Lâm|Khảo cứu nông lâm'), ('Trường Đại học Nông Lâm', 'Đại học Nông Lâm|Học viện Nông Lâm'), ('Viện Khoa học Nông nghiệp', '[Vv]iện Khoa học [Nn]ông nghiệp'), ('Viện Nghiên cứu lúa đồng bằng sông Cửu Long', '[Ll]úa [Đđ]ồng bằng sông Cửu Long'), ('Viện Lúa quốc tế (IRRI)', 'IRRI|Lúa [Qq]uốc tế'), ('Trường Đại học Kyushu', 'Kyushu'), ('Trường Đại học Kyoto', 'Đại học (?:[Tt]ổng hợp )?Kyoto'), ('Trường Lasan Taberd', 'Taber[dt]'), ('Đại học Saint John’s', r"S(?:ain)?t\.? ?John"), ('Đài Tiếng nói Việt Nam', None), ('Hợp tác xã Đông Phương Hồng', 'Đông Phương Hồng')],
 'Giống cây trồng': [('Nông Nghiệp 1 (NN1)', r'Nông [Nn]ghiệp 1\b|NN1\b|NN-1\b'), ('NN8-388', r'NN8 ?- ?388|388'), ('NN75-1', r'NN75 ?- ?1|75-1'), ('Chiêm 314', 'Chiêm 314'), ('Saisubao', None), ('Ba Thắc', None), ('Bunko', None), ('IR8', r'IR ?8\b'), ('Lúa thơm ST', r'\bST ?\d+|lúa thơm ST'), ('Dưa hấu tam bội', 'tam bội|dưa hấu không h[ạộ]t'), ('Dưa lê', '[Dd]ưa lê'), ('Khoai lang', '[Kk]hoai lang'), ('Cà chua', '[Cc]à chua'), ('Rau muống', '[Rr]au muống'), ('Đu đủ', '[Đđ]u đủ'), ('Bèo dâu', '[Bb]èo (hoa )?dâu'), ('Điền thanh', '[Đđ]iền thanh')],
 'Kỹ thuật, khoa học': [('Độ đồng đều', '[Đđ]ộ đồng đều'), ('Thâm canh', '[Tt]hâm canh'), ('Bờ vùng, bờ thửa', '[Bb]ờ vùng'), ('Cấy thẳng hàng', '[Cc]ấy thẳng hàng'), ('Cào cỏ cải tiến', '[Cc]ào cỏ cải tiến'), ('Cấy nông tay', 'nông tay|[Cc]ấy nông'), ('Đa bội thể', '[Đđ]a bội'), ('Di truyền học', '[Dd]i truyền học'), ('Lai tạo giống', '[Ll]ai tạo'), ('Tăng vụ', '[Tt]ăng vụ'), ('Lúa xuân', '[Ll]úa [Xx]uân|[Vv]ụ [Xx]uân')],
 'Danh hiệu, sự kiện': [('Anh hùng Lao động', '[Aa]nh hùng [Ll]ao động'), ('Giải thưởng Hồ Chí Minh', '[Gg]iải thưởng Hồ Chí Minh'), ('Giải thưởng Lương Định Của', '[Gg]iải thưởng Lương Định Của'), ('Huân chương Lao động', '[Hh]uân chương Lao động'), ('Đại biểu Quốc hội', '[Đđ]ại biểu Quốc hội'), ('Tập kết ra Bắc', '[Tt]ập kết')],
}
PEOPLE_SKIP = {'Hồ Chí Minh', 'Lương Định Của'}
