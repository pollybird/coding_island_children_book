# 第20讲 切片与嵌套
nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[:3])
print(nums[2:])
print(nums[-3:])

nums2 = [10, 20, 30, 40, 50, 60]
print(nums2[::2])
print(nums2[::-1])

nums3 = [10, 20, 30, 40, 50]
part = nums3[1:4]
part[0] = 99
print(part)
print(nums3)

students = [
    ["小明", 92],
    ["小红", 87],
    ["小刚", 76],
    ["小美", 100]
]

print(students[0])
print(students[0][0])
print(students[0][1])

for row in students:
    print(f"{row[0]}：{row[1]} 分")

for i in range(len(students)):
    name = students[i][0]
    score = students[i][1]
    print(f"{i + 1}. {name}：{score} 分")
