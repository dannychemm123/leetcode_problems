class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_length = 0
        set_char = set()
        for right in range(len(s)):
            while s[right] in set_char:
                set_char.remove(s[left])
                left+=1
            set_char.add(s[right])
            max_length = max(max_length,right-left+1)
        return max_length

print(Solution().lengthOfLongestSubstring("abcabcbb"))
print(Solution().lengthOfLongestSubstring("bbbbb"))
print(Solution().lengthOfLongestSubstring("pwwkew"))
print(Solution().lengthOfLongestSubstring("dvdf"))

          
                

        # while right < len(s):
        #     if s[right] not in s[left:right]:
        #         right += 1
        #         max_length = max(max_length, right - left)
        #     else:
        #         left += 1
        # return max_length
        

            

    
