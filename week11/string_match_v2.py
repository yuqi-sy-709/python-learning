def get_next(pat):
    m = len(pat)
    nxt = [-1] * m
    j, k = 0, -1
    while j < m - 1:
        if k == -1 or pat[j] == pat[k]:
            j += 1
            k += 1
            nxt[j] = k
        else:
            k = nxt[k]
    return nxt

def kmp_match(text, pat):
    n, m = len(text), len(pat)
    if m == 0:
        return 0
    nxt = get_next(pat)
    i, j = 0, 0
    while i < n and j < m:
        if j == -1 or text[i] == pat[j]:
            i += 1
            j += 1
        else:
            j = nxt[j]
    if j == m:
        return i - m
    return -1

print(get_next("aabaabaaa"))
print(get_next("ababaca"))

print(kmp_match("abababcababaca", "ababaca"))   # 7
print(kmp_match("hello", "ll"))                 # 2
print(kmp_match("hello", "xyz"))                # -1