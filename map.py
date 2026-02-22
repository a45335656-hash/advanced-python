list1=[1,2,3,4,5,6]
list2=[7,8,9,10,11]
result=list(map(lambda x,y:x+y,list1,list2))
print("addition equals to",result)
def square(n) :
    return n*n
numbers=[1,2,3,4,5,6,7]
squaredlist=list(map(square,numbers))
print("the square of these numbers are",squaredlist)
