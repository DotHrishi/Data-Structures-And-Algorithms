s="azyxyyzaaaa"
q=["d","a","y","x"]
hash_list=[0]*26

for i in s:
    ascii_value=ord(i)
    index=ascii_value-97
    hash_list[index]+=1

for i in q:
    ascii_value=ord(i)
    index=ascii_value-97
    print(hash_list[index])