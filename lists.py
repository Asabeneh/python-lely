'''
List is an indexed and order collection of items and it is muttable/modifiable.

'''
nums = [1, 2, 3, 4, 5, 6] # 4
print(nums[0])
print(nums[1])
print(nums[2])
print(nums[3])

last_index = len(nums) - 1
print(nums[last_index])
print(nums[-4])
print(nums[last_index] == nums[-1])
print(nums[-2])
print(nums[-3])
print(nums[-4])
print(nums[1:3]) # [2, 3]
print(nums[0:2])
print(nums[0:3])
print(nums[1:])
print(nums[1:4])
print(nums[-3:-1])
# Both in zero index and negative index:
print(nums[2:4])
print(nums[-4:-2])

# Modifiying the the data
nums[0] = 100
print(nums)
nums[-1] = 80
print(nums)

nums.append(90)
print(nums)
nums.extend([100, 110, 120])
print(nums)

print(type((10,)))
print((1, 2, 3, 4, 5))
print((10,))

nums.insert(1, 50)
print(nums)
nums.insert(6, 70)
print(nums)



