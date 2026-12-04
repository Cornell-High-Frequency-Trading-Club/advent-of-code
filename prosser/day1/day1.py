from collections import Counter


class Solution:
    
    def __init__(self, nums):
        self.nums = nums #input the numbers from website
        
    def day1(self):
        counts = Counter(nums)

        product = 1 
        most_common = [] # (num, count)

        for num, count in counts.most_common(3):
            product *= num
            most_common.append((num, count))
        
        return product, most_common
            
            
    def day2(self):
        counts = Counter(nums)
        
        product = 1 
        least = [] # (num, count)
        
        #print(counts.most_common()[:-3])

        for num, count in counts.most_common()[-3:]:
            product *= num
            least.append((num, count))
        
        return product, least
        
    
    
nums = []

with open("nums.txt") as f:
    for num in f.read().split():
        nums.append(int(num))
        
sol = Solution(nums)

prod, most = sol.day1()

print(f'day1: 3 most common: {most} | product: {prod}\n\n')

prod, least = sol.day2()

print(f'day2: 3 least common: {least} | product: {prod}\n\n')