"""LC 459 重复的子字符串｜2026-11-28 AC 存档（通过 133/133，38ms，19.48MB）

思路：pi 数组（前缀函数，从 0 开始的口径，与 string_match_v2.py 里 -1 起点的 get_next 是两套写法，不可混用）
nxt[i] = s[0..i] 的最长相等前后缀长度；若最后一位 nxt[-1] = l > 0 且 n 能被 (n - l) 整除，则整串由重复子串构成。
"""


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        nxt = [0] * n
        j = 0
        for i in range(1, n):
            while j > 0 and s[i] != s[j]:
                j = nxt[j - 1]
            if s[i] == s[j]:
                j += 1
            nxt[i] = j
        l = nxt[-1]
        return l != 0 and n % (n - l) == 0


if __name__ == "__main__":
    print(Solution().repeatedSubstringPattern("abab"))       # True
    print(Solution().repeatedSubstringPattern("aba"))        # False
    print(Solution().repeatedSubstringPattern("abcabcabc"))  # True
    print(Solution().repeatedSubstringPattern("a"))          # False
