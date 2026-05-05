import math
input = """269194394-269335492,62371645-62509655,958929250-958994165,1336-3155,723925-849457,4416182-4470506,1775759815-1775887457,44422705-44477011,7612653647-7612728309,235784-396818,751-1236,20-36,4-14,9971242-10046246,8796089-8943190,34266-99164,2931385381-2931511480,277-640,894249-1083306,648255-713763,19167863-19202443,62-92,534463-598755,93-196,2276873-2559254,123712-212673,31261442-31408224,421375-503954,8383763979-8383947043,17194-32288,941928989-941964298,3416-9716"""
ranges = input.split(",")
sum = 0

for id_range in ranges:
    values = id_range.split("-")
    lb = int(values[0])
    ub = int(values[1])

    for i in range(lb, ub+1): #values
        value = str(i)

        divisors = set()
        for x in range(1, int(math.isqrt(len(value))) + 1):
            if len(value) % x == 0:
                divisors.add(x)
                divisors.add(len(value) // x)
        divisors.remove(len(value))
        

        for j in divisors: #windows
            split_str = [value[i:i+j] for i in range(0, len(value), j)]
            if all(v == split_str[0] for v in split_str):
                sum = sum + int(value)
                break
            
    
print(sum)
