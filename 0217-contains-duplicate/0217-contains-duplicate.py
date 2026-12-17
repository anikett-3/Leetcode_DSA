class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:


        freq_map = {}  # empty dictionary/hashmap     and here - freq_store_in_hashmap
        
        for i in range(0,len(nums)):
            freq_map[nums[i]]  = freq_map.get(nums[i],0)  + 1

        for x in freq_map:
            if (freq_map[x] > 1):
                return True
        return False