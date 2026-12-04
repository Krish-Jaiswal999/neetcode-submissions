class Solution:

    def encode(self, strs: List[str]) -> str:
        s=''
        for i in strs:
            s=s+str(len(i))+'#'+i
        return s
    def decode(self, s: str) -> List[str]:
        n=''
        k=''
        j=-1
        f=0
        l=[]
        for i in s:
            if i.isdigit() and 0==f:
                n=n+i
                j=-1
            elif '#'==i and j<=0:
                j=int(n)
                n=''
                f=1
            elif j!=0 and j!=-1:
                k=k+i
                j-=1
            if 0==j:
                l.append(k)
                k=''
                f=0

        return l


            


