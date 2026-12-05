def max_area(nums):
    left= 0            #left ko 0 liya
    right=len(nums)-1  #right ko ending liya
    best=0             #best ko reset kiya(mtlb fresh calculation ho sake isliye 0 bol diya )
    while right>left:  #jab tak right ka index left se bada hai
        y= min(nums[left],nums[right]) # current time me left aur right me se minimum nikalna 
        best=max(best,y*(right-left))#best ki value ko max banaye rakhne ke liye
        if nums[left]<nums[right]: #agar right ki value left se badi hui to
            left+=1       #left ki value 1 se badha diyo
        else:
            right-=1     #warna right ko ghata diyo 
    return best