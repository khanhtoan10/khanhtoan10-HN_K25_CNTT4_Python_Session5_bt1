branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

revenue_matrix = []

for branch in range(1, branch_count + 1):
    branch_revenue = []
    print(f"\n--- Nhập dữ liệu cho Chi nhánh {branch} ---")
    
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        branch_revenue.append(revenue)
        
    revenue_matrix.append(branch_revenue)

print("\n-------------- Kết quả --------------")
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        actual_revenue = revenue_matrix[branch - 1][month - 1]
        print(f"Chi nhánh {branch}, tháng {month}: {actual_revenue} triệu đồng")