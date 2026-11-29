•Two Sum (#1)

def twosum(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return [i,j]


For example:- 

Array was:-  nums=[1,5,6,7,8,9,2]
                     target= 7

Code :- 

def twosum(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return [i,j]

nums=[1,5,6,7,8,9,2]
target=7
print(twosum(nums))