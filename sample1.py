def sum_of_squares(num):
    digits=[]
    while num>0:
        digits.insert(0,num%10)
        num//=10
    return digits








print(sum_of_squares(12))