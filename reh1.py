#n - размер входных данных, количество эллементов 
#1 время растет квадратично. На каждом шаге заново с нуля складывает все элементы с самого начала
def prefix_naive(lst):
    n=len(lst) 
    prefix=[]
    for i in range(n):
        s=0
        for j in range(i+1):
            s+=lst[j]
        prefix.append(s)
    return prefix
#2 время растет линейно. Проходит список один раз, просто прибавляя новый эллемент к уже готовой сумме
def prefix_fast(lst):
    n=len(lst)
    prefix=[0]* n 
    if n==0:
        return prefix
    prefix[0]=lst[0]
    for i in range(1,n):
        prefix[i]=prefix[i-1]+lst[i]
    return prefix
lst=[1,2,6,10,15]
print(prefix_naive(lst))
print(prefix_fast(lst))
# O(n) лучше чем O(n**2), потому она быстрее и не пересчитывает старое. Она просто берет готовую сумму с прошлого шага и прибавляет один новый элемент, а первая каждый раз считает все с нуля