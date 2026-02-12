def calcAvg(nums):
    if nums:
        print(sum(nums)/len(nums))
    else:
        print(ValueError)

nums = []
calcAvg(nums)