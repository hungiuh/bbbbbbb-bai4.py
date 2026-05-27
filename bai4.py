age = int(input('Nhập tuổi'))
sbp = int(input('Nhập huyết áp'))
glucose_blood = int(input('Nhập đường huyết'))
#gộp điều kiện cho gọn!
if((age >=0 and age <75)and(sbp >= 90 and sbp <= 140)and(glucose_blood <= 150 and glucose_blood > 0)):
    print('Đủ điều kiện')
else:
    print('không đủ điều kiện')