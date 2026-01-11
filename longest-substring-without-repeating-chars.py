class Solution:
	# Solution - 1
	def lengthOfLongestSubstring(self, s: str) -> int:
		charSet = set()
		left = 0
		res = 0

		for r in range(len(s)):
			while s[r] in charSet:
				charSet.remove(s[left])
				left += 1 # move left pointer twoards right
			charSet.add(s[r])
			res = max(res, r - left + 1)
		return res
	
	# Solution 2
	def sol2(self, s: str) :
		for i in range(len(s)):
			for j in range(i+1, len(s) + 1):
				print(s[i:j])


obj = Solution()
print(obj.sol2("abcabcbb"))
