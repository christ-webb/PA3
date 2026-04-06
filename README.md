# COP4533 - PA3
## Programming Assignment 3: Highest Value Longest Common Sequence

### Team Members
Christopher Webb - 50608994

### Requirements
Language: Python 3.x

### Build/Compilation Instructions
1. Clone the Repository
2. Run "main.py" to test the input files

To run the example tests: use this example command and compare the result to "tests/example1.out"

```Bash
python3 src/main.py tests/example1.in
```

### Assumptions
#### Input Format
- Input file must follow the format of: K representing the number of characters in the alphabet, followed by K lines of char-value pairs. Then the input also gives string A and B. 
- This implementation assumes that the char-value pairs are separated by a single space and that strings are on their own lines without leading or trailing spaces
- The scores assigned to characters are assumed to be integers
- Chars are case-sensitive
#### Output Format
- Value
- Longest Common Sequence

## Written Component
### Question 1
![HVLCS Runtime Graph](image.png)

### Question 2
**Definition:** Let dp[i][j] represent the maximum total value of a common subsequence between the prefix of strA of length i (from index 0 to i-1) and the prefix of strB of length j (from index 0 to j-1).

dp[i][j] = 
  0                                if i = 0 or j = 0
  dp[i-1][j-1] + scoreMap[strA[i-1]]  if strA[i-1] == strB[j-1]
  max(dp[i-1][j], dp[i][j-1])      if strA[i-1] != strB[j-1]

**Base Cases:**
- dp[0][j] = 0: If strA is an empty string, the value of any common subsequence is 0. 
- dp[i][0] = 0: If strB is an empty string, the value of any common subsequence is 0.

**Proof of Correctness**
The recurrence is correct because it builds the optimal solution from smaller subproblems.
- If the characters at the current positions match, we achieve the highest value by including this character in the subsequence. The remaining best value is dp[i-1][j-1].
- If the characters at the current positions do not match, the optimal solution cannot include both characters at these indices and thus skips at least one of them. The best of them is the maximum of the two resulting subproblems
- By iterating through all combinations of i and j, we fill the entire table. The final answer is stored in dp[m][n] which represents the maximum value for the complete versions of both strings. 


### Question 3
```Bash
Hvlcs(strA, strB, scoreMap):
    m = length(strA)
    n = length(strB)
    OPT(i, 0) = 0 for i = 0 to m
    OPT(0, j) = 0 for j = 0 to n

    for i from 1 to m:
        for j from 1 to n:
            if strA[i-1] == strB[j-1]:
                val = scoreMap.get(strA[i-1])
                OPT[i][j] = OPT[i-1][j-1] + val
            else:
                OPT[i][j] = max(OPT[i-1][j], OPT[i][j-1])

    return OPT[m][n]
```

The runtime of this algorithm is O(m * n)