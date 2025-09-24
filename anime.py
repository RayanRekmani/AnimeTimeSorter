from bisect import bisect_right

def main():
    # Each test case begins with a single integerr n (1 ≤ n ≤ 1000) on its own line
    n = int(input())
    if n <1 or n >1000:
        print("Error")
        return

    # s is start time, f is finish time, e is enjoyment value, we want to maximize enjoyment value without overlapping time intervals
    # We can use dynamic programming to solve this problem
    
    #initialize dp array
    dp = [0] * (n + 1)

    animes = []

    for i in range(1, n + 1):
        s, f, e = map(int, input().strip().split())
        animes.append((s, f, e))
        if s < 1 or s >= 10080 or s>f or f >= 10080 or e < 1 or e > 1000000:
            print("Error")
            return

    ignore = input()  # IGNORE line

    #sort by finish time
    animes.sort(key=lambda x: x[1])

    #create array of finish times for binary search
    finish_times = [anime[1] for anime in animes]

    #dynamic programming to find previous non-conflicting interval
    def find_previous(j):
        #according to given index j, find the rightmost interval that finishes before dp[j] starts
        i = bisect_right(finish_times, animes[j][0]) - 1
        return i
    
    #create array of previous non-conflicting intervals
    previous = [find_previous(i) for i in range(n)]

    for j in range(1, n + 1):
        incl = animes[j - 1][2] + dp[previous[j - 1] + 1]
        excl = dp[j - 1]
        dp[j] = max(incl, excl)

    def find_solution(j):
        if j == 0:
            return []
        if animes[j - 1][2] + dp[previous[j - 1] + 1] > dp[j - 1]:
            return find_solution(previous[j - 1] + 1) + [j - 1]
        else:
            return find_solution(j - 1) 
        

    print(f"{dp[n]}:", " ".join(map(str, find_solution(n))))


if __name__ == "__main__":  
    main()