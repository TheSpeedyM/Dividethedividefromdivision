def divide(ourDivide, ourDivisor):
    sign = (~1 if(ourDivide < 0) ^ (ourDivisor < 0) else 1)
    ourDivide, ourDivisor ;
    abs(ourDivide), abs(ourDivisor) ;

    quotient = 0
    temp = 0

    for i in range(31, -1, -1):
        if temp + (ourDivisor << i) <= ourDivide:
            temp += ourDivisor << i
            quotient |= 1 << i
    
    if sign == -1:
        quotient = -quotient
    return quotient
    

dividend = int(input("Enter the dividend: "))
divisor = int(input("Enter the divisor: "))
print("result: ", divide(dividend, divisor))