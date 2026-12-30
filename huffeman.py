class compressor:
    def __init__(words):
        self.words=words
        self.counts=counts
        self.left=left
        sefl.right=right
    counts={}
    acsiiformofword=word.encode("utf-8")
   
    for i in acsiiformofword:
        counts[i]=counts.get(i,0)+1
    arr=list(counts.values())
    min_heap(arr)
    
    def heaping(arr,n,i):
        smallest=i
        self.left=2*i + 1
        self.right=2*i + 2

        if self.left<n and arr[self.left]<arr[smallest]:
            smallest = left
        if self.right< n and arr[self.right]<arr[smallest]:
            smallest = right 
        if smallest!= i:
            arr[smallest],arr[i]=arr[i],arr[smallest]
            heaping(arr,n,smallest)
    def min_heap(arr):
        n=len(arr)
        for i in range (n//2-1,-1,-1):
            heaping(arr,n,i)
        return arr



    
        
    