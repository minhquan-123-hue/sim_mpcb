"""
số lượng nhiễm sắc thể của loài(2n) ?
số lượng nhiễm sắc thể của những đứa con ?
bao nhiêu cặp NST khi phân chia ?
"""

# datas
N_zero = 1#cell
k = 5#chu kỳ phân bào
total_NST = 1472

# câu 1: ta có total_NST = N0*2n*2^k
# 2n = total_NST / N0 * 2^k
# 2n = 1472 / 1 * 2^5
# 2n = 46
two_n = 46

# câu 2: children_NST
children_NST = N_zero * two_n * (2**k - 1)
print("số lượng NST con: ",children_NST)

# câu 3: 
# vì có 46 NST trong cơ thể của loài
# khi nó phân chia nó sẽ tạo ra 46 cặp NST
# và khi tách thì lại có 46 - 46 NST riêng biệt
# và ánh xạ giống nhau

