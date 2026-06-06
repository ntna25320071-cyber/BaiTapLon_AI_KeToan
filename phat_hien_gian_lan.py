import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
import seaborn as sns
import os

def phan_tich_gian_lan(file_path):
    print("=== BẮT ĐẦU XỬ LÝ DỮ LIỆU TÀI CHÍNH ===")
    
    # 1. Kiểm tra file tồn tại
    if not os.path.exists(file_path):
        print(f"Lỗi: Không tìm thấy file tại đường dẫn: {file_path}")
        return

    # 2. Đọc file
    df = pd.read_csv(file_path)
    print(f"Đã tải dữ liệu thành công. Tổng: {df.shape[0]} dòng, {df.shape[1]} cột.")
    
    # 3. Làm sạch dữ liệu (lọc cột số)
    cac_cot_so = df.select_dtypes(include=[np.number]).columns
    X = df[cac_cot_so].fillna(df[cac_cot_so].mean())
    
    # 4. Mô hình Isolation Forest
    model = IsolationForest(contamination=0.05, random_state=42)
    df['Ket_Qua_AI'] = model.fit_predict(X)
    
    # 5. Xuất danh sách nghi vấn
    anomalies = df[df['Ket_Qua_AI'] == -1]
    anomalies.to_csv("danh_sach_nghi_van_gian_lan.csv", index=False)
    print(f"AI đã quét xong. Tìm thấy {len(anomalies)} giao dịch đáng ngờ.")
    print("Đã xuất danh sách vào file: 'danh_sach_nghi_van_gian_lan.csv'")
    
    # 6. Vẽ biểu đồ (Đã sửa lỗi chọn cột)
    if len(cac_cot_so) >= 1:
        plt.figure(figsize=(10, 6))
        
        # Nếu chỉ có 1 cột số, vẽ biểu đồ dạng dải (strip plot)
        if len(cac_cot_so) == 1:
            sns.stripplot(data=df, y=cac_cot_so[0], hue='Ket_Qua_AI', palette={1: 'blue', -1: 'red'}, jitter=True)
        else:
            # Nếu có từ 2 cột trở lên, vẽ biểu đồ tán xạ như cũ
            sns.scatterplot(data=df, x=cac_cot_so[0], y=cac_cot_so[1], 
                            hue='Ket_Qua_AI', palette={1: 'blue', -1: 'red'}, alpha=0.6)
            
        plt.title('BIỂU ĐỒ PHÂN TÍCH GIAO DỊCH BẤT THƯỜNG')
        output_path = r'E:\ÁNH\BaiTapLon_AI_KeToan\bieu_do_gian_lan.png'
        plt.savefig(output_path)
        print(f"Đã lưu biểu đồ thành công tại: {output_path}")
        plt.close()
    else:
        print("Dữ liệu không có cột số nào để vẽ biểu đồ!")

if __name__ == "__main__":
    # Đảm bảo tên file khớp với file dữ liệu của bạn trong thư mục ổ E
    ten_file = 'financial_anomaly_data.csv'
    phan_tich_gian_lan(ten_file)
    # Đảm bảo phần này nằm ở cuối cùng của file phat_hien_gian_lan.py
if __name__ == "__main__":
    # Đảm bảo tên file này khớp chính xác với file dữ liệu .csv của bạn
    # Nếu file nằm trong folder con, hãy sửa thành 'tên_folder/tên_file.csv'
    ten_file = 'financial_anomaly_data.csv'
    
    try:
        phan_tich_gian_lan(ten_file)
    except Exception as e:
        print(f"Có lỗi xảy ra trong quá trình chạy: {e}")