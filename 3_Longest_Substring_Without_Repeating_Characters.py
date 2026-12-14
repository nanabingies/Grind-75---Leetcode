class Solution:
    # def lengthOfLongestSubstring(self, s: str) -> int:
    #     max_length = 0
        
    #     for i in range(len(s)):
    #         seen = set()
            
    #         for j in range(i, len(s)):
    #             if s[j] in seen:
    #                 break
    #             seen.add(s[j])
    #             max_length = max(max_length, len(seen))
                
    #     return max_length
    
    def lengthOfLongestSubstring(self, s: str) -> int:
        ### Sliding window technique
        left = 0
        seen = set()
        max_length = 0
        
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
                
            seen.add(s[right])
            max_length = max(max_length, len(seen))
            
        return max_length

    
if __name__ == "__main__":
    soln = Solution()
    
    s = "abcabcbb"
    print(soln.lengthOfLongestSubstring(s))
    
    s = "bbbbb"
    print(soln.lengthOfLongestSubstring(s))
    
    s = "pwwkew"
    print(soln.lengthOfLongestSubstring(s))
    
    s = "1R1T7"
    print(soln.lengthOfLongestSubstring(s))