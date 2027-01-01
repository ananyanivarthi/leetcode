from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        #Step1 -> Count
        count = Counter(nums)
        #Step2 -> make shelf
        shelf = [[] for _ in range(len(nums)+1)]
        for num,freq in count.items():
            shelf[freq].append(num)
        #Step3 -> look right to left
        result = []
        for i in range(len(shelf)-1,0,-1):
            for num in shelf[i]:
                result.append(num)
                if len(result) == k:
                    return result