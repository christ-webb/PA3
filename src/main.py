import sys
from pathlib import Path

def solveHvlcs(strA, strB, scoreMap):
    m, n = len(strA), len(strB)

    dp = [[0] * (n + 1) for r in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if strA[i-1] == strB[j-1]:
                val = scoreMap.get(strA[i-1], 0)
                dp[i][j] = val + dp[i-1][j-1]
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    finalScore = dp[m][n]

    seq = []
    i, j = m, n
    while i > 0 and j > 0:
        if strA[i-1] == strB[j-1]:
            seq.append(strA[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1

    return finalScore, "".join(reversed(seq))

def loadFile(path):
    with open(path, 'r') as f:
        k = int(f.readline().strip())
        
        vals = {}
        for i in range(k):
            row = f.readline().split()
            if len(row) == 2:
                char, score = row[0], int(row[1])
                vals[char] = score

        a = f.readline().strip()
        b = f.readline().strip()

        return a, b, vals

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_input_file>")
        sys.exit(1)
    
    filePath = Path(sys.argv[1])
    
    try:
        wordA, wordB, pointMap = loadFile(filePath)
        total, res = solveHvlcs(wordA, wordB, pointMap)

        print(total)
        print(res)
        
    except FileNotFoundError:
        print(f"Error: File '{filePath}' not found.")
    except Exception as e:
        print(f"Error: {e}")