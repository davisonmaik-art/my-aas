 #1
nums = {1,2,3,4,5,5}
print(nums)


#2
nums ={1,2,3,4,5,6}
nums.issuperset({1,2,3,4,5,6})
print(nums)


#3
# nums1 = {1,2,3,4,5}
# nums2 = {6,7,8,9,10}
# print(nums1 + nums2)


#4
nums = {1,2,3,4}
nums.remove(1)
print(nums)


#5
a = {1,2,3,4,5}
b = {6,7,8,9,10}
print(a | b)


#6
a = {1,2,3,4,5}
b = {5,6,7,8,9,10}
print(a & b)


#7
a  = {1,2,3}
b = {5,6,7}
print(a - b)


#8
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 1}
# print(set1 ^ set2)




#9
my_set = {10, 20, 30, 40, 50}

element = 30

if element in my_set:
    print("Элемент бар")
else:
    print("Элемент жок")

