


#def natural(n):

    #if n==0:
    
   #  return
  #  print(n)
 #   return natural(n-1)
#n=int(input("Enter the value of n:"))


#direct recursion
#def func ():
  #  base condn:
     
 #   return
#code
#    return [recursive calls]


def is_even(n):
    if n == 0:
        return True
    else:
        return is_odd(n-1)

def is_odd(n):
    if n == 0:
        return False
    else:
        return is_even(n-1)

