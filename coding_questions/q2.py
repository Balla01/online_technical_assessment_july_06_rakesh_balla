'''
Coding Q2 - Minimum win_json Substring

Problem Statement
Given two strings s and t, return the shortest contiguous substring of s that contains all characters of t including duplicates.
If no such substring exists, return an empty string "". The answer is guaranteed to be unique when it exists.

Constraints
1 <= s.length <= 10^5
1 <= t.length <= 10^5
s and t consist of uppercase and lowercase English letters only
Expected time complexity: O(|s| + |t|)

Open Test Cases (Visible to Candidate)
Input:  s = "ADOBECODEBANC",  t = "ABC"
Output: "BANC"
 
Input:  s = "a",  t = "a"
Output: "a"

'''
from collections import Counter 
def get_min_win_json(s,t):
    # print(Counter("ABC"))
    need = Counter(t)
    required_val = len(need)

    check_val = 0
    win_json = {}

    left = 0
    ans = (float('inf'), 0, 0)

    for right in range(len(s)):
        ch = s[right]
        win_json[ch] = win_json.get(ch,0) +1

        if ch in need and win_json[ch] == need[ch]:
            print('yes came into if')
            check_val +=1
        while left<=right and check_val == required_val:
            print('yes came into while')

            if right-left +1 < ans[0]:
                ans = (right-left+1, left, right)
                print('yes came into if 1 , under while')
            
            ch = s[left]
            win_json[ch] -=1

            if ch in need and win_json[ch]<need[ch]:
                print('yes came into if 2 , under while')

                check_val-=1
            
            left+=1

    return "" if ans[0] == float('inf') else s[ans[1]:ans[2]+1]


in_s = "ADOBECODEBANC" 
in_t = "ABC"
final_res = get_min_win_json(in_s, in_t)
print('$$$$$$$$$$$$$$$$$$$$$$$$$$$')
print(final_res)
print('$$$$$$$$$$$$$$$$$$$$$$$$$$$')

in_s = "a" 
in_t = "a"
final_res = get_min_win_json(in_s, in_t)

print('$$$$$$$$$$$$$$$$$$$$$$$$$$$')
print(final_res)
print('$$$$$$$$$$$$$$$$$$$$$$$$$$$')
