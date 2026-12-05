def max_area(nums):
    left= 0
    right=len(nums)-1
    best=0
    while right>left:
        y= min(nums[left],nums[right])
        best=max(best,y*(right-left))
        if nums[left]<nums[right]:
            left+=1
        else:
            right-=1
    return best