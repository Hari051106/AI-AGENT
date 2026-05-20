def decimal_base(a,n):
    res = int("".join(map(str,a)))
    res = res + n
    res_str = str(res)
    res_split = res_str.split()
    result_arr = list(map(int, res_split))
    return result_arr
def binary_base(a,n):
    res = int("".join(map(str,a)), 2)
    res = res + n
    res_str = bin(res)[2:]
    res_split = res_str.split()
    result_arr = list(map(int, res_split))
    return result_arr
num1 = [1,2,3] 
n1 = 5
result = decimal_base(num1, n1)
print(result)
num2 = [1,0,1]
n2 = 5
result2 = binary_base(num2, n2)
print(result2)  
num3 = [1]
n3 = 9
result3 = decimal_base(num3, n3)
print(result3)