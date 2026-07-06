'''
Coding Q3 - Generate All Permutations of a String

Problem Statement
Given a string s of distinct lowercase characters, return a list of all possible permutations of s.
You must implement the permutation generation from scratch using backtracking.
Use of any built-in permutation library functions (e.g., itertools.permutations) is NOT allowed.
The output list may be returned in any order.

Constraints
1 <= s.length <= 8
All characters in s are distinct lowercase English letters
Expected time complexity: O(n × n!)

Open Test Cases (Visible to Candidate)
Input:  s = "abc"
Output: ["abc","acb","bac","bca","cab","cba"]  (any order)
 
Input:  s = "ab"
Output: ["ab","ba"]  (any order)


'''



def permutate_input(in_s):
    result = []
    already_done = [False]*len(in_s)

    def backtrack_res(in_):
        if len(in_) == len(in_s):
            result.append("".join(in_))
        for i in range(len(in_s)):
            print(i, in_s)
            if already_done[i]:
                continue
            
            already_done[i] = True
            in_.append(in_s[i])

            backtrack_res(in_)

            already_done[i] = False

    backtrack_res([])

    return result

strin_in = "abc"
permutation_result = permutate_input(strin_in)
print(permutation_result)