import array as arr


array_num = arr.array("i",[1, 3, 5, 3, 8, 9, 3])
print("Original array:"+str(array_num))


print(array_num.count(3))
array_num.reverse()
print(array_num)