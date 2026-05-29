def classify_heart_rate(heart_rate):
    if heart_rate > 120:
        return "RED - Nguy kịch! Cần xử lý ngay."
    elif heart_rate > 100:
        return "YELLOW - Bất thường. Theo dõi sát sao."   
    elif heart_rate < 60:
        return "BLUE - Nhịp tim chậm. Cần siêu âm."
    else:
        return "GREEN - Ổn định. Hãy chờ ở sảnh."
print("---- HỆ THỐNG PHÂN LOẠI CẤP CỨU ----")
nhip_tim = int(input("Nhập nhịp tim của bệnh nhân (bpm): "))
ket_qua = classify_heart_rate(nhip_tim)
print("Kết quả phân loại:", ket_qua)
print("Quá trình hoàn thành.")