"""
tìm k - số chu kỳ thực hiện phân bào
tìm tổng số tế bào con
"""

# datas
n = 4#nst từ bố hoặc mẹ
NST = 2*n#NST kết hợp từ bố mẹ
N_zero = 3# từ trong mầm sinh dục của ruồi giấm
children_NST = 744#NST

# ta có : children_NST = N0*2n*(2^k-1)
# 2^k = (children_NST / (N0*2n)) + 1
# 2^k = 744/24 + 1
# 2^k = 32
# log2^32  = 5
k = 5# chu kỳ phân bào

# câu 2: tổng số tế bào con là
cells = N_zero * 2**k
print("tổng số tế bào: ",cells)
