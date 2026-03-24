n1=[1,2,3]
n2=[4,5,6]

result=map(lambda x,y: x+y,n1,n2)
print("Addition of two lists",list(result))

n3=[1,5,8,9,3,2]
def sq(n):
    return n*n
square=list(map(sq, n3))
print("Square of number is ",square)