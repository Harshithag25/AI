#Variance

class Solution():
    def Variance(self):
        arr= list(map(int,input("Enter numbers: ").split()))
        m= sum(arr) / len(arr)

        total=0
        for x in arr:
            total += (x-m) ** 2 

        var= total/ len(arr)
        return var 

sol= Solution()
print("Variance: ", sol.Variance()) 
