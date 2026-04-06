# COP4533 - PA2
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