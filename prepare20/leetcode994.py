class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        seeing=[]
        nex=[]
        y=len(grid)
        x=len(grid[0])
        required=0
        for my in range(y):
            for mx in range(x):
                if grid[my][mx]==2:
                    seeing.append((my,mx,0))
                if grid[my][mx]==1:
                    required+=1
        res=0
        while seeing:
            nex=[]
            for my,mx,cost in seeing:
                if grid[my][mx]==0:
                    continue
                grid[my][mx]=0
                required-=1
                res=max(res,cost)
                for a,b in [[1,0],[-1,0],[0,1],[0,-1]]:
                    ny=my+a
                    nx=mx+b
                    if 0<=ny<y and 0 <=nx<x and grid[ny][nx]==1:
                        nex.append((ny,nx,cost+1))
            seeing=nex.copy()
        
        if required>0:
            return -1
        return res
grid= [[2,1,1],[1,1,0],[0,1,1]]
print(Solution.orangesRotting(None,grid))
211
011
101