"""
tính vị trí con kiến trên dải mobius sau 2 giây
tính vị trí của con kiến trên dải mobius sau 5 giây
"""

# datas
L = 10.0#length of the mobius strip
w = 4.0#width of the mobius strip
ant_pos = [2.0,-1.5]#initial position of the ant
delta_u = -1.0#change in u per second, v = -1.5 as is

# sau 2 giây vị tọa độ mới của con kiến là
ant_pos_2s = [ant_pos[0] + delta_u * 2, ant_pos[1]]
print("Vị trí con kiến sau 2 giây: ", ant_pos_2s)

# sau 5 giây vị trí mới của con kiến là
ant_pos_5s = [10.0 + (ant_pos[0] + delta_u * (5 + 2)), ant_pos[1]]
print("Vị trí con kiến sau 5 giây: ", ant_pos_5s)
# tức là thuộc nửa trên
