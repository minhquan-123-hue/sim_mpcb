"""
số lượng con sau khi phân chi là bao nhiêu ?
số lượng nhiễm sắc thể tổng là bao nhiêu ?
số lượng nhiễm sắc thể của những đứa con mới là bao nhiêu ?
"""

# datas
n = 12#NST từ dad or mom
NST = 2*n#NST của dad mom
N_zero = 5#cell lúc đầu
k = 4#phân chia 4 chu kỳ

# câu 1: số lượng tế bào
cells = N_zero * (2**k)
print("tổng số cells: ",cells)

# câu 2: số lượng NST
total_NST = NST * cells
print("tổng NST: ",total_NST)

# câu 3: số lượng NST con
init_NST = N_zero * NST
children_NST = total_NST - init_NST
print("NST con: ",children_NST)

