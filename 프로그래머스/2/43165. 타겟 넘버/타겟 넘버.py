def solution(numbers, target):
    answer = 0
    n=len(numbers)
    
    def dfs (idx, total):
        if idx==n:
            if total==target:
                return 1
            else:
                return 0
        plus=dfs(idx+1, total+numbers[idx])
        minus=dfs(idx+1, total-numbers[idx])
        return plus+minus
    return dfs(0,0)