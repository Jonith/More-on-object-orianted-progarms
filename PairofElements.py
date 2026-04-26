class PairElements:
    def twosums(self,nums,target):
        lookup={}
        for i,num in enumerate(nums):
            if target-num in lookup:
                return (lookup[target - num],i)
            lookup[num]=i

values=(int(input("Enter sum:")))
print("index1 =%d, index2 =%d" % PairElements().twosums((10,20,30,40,50,60,70,80,90,100),values))