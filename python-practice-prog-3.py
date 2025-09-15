lst = [12,24,35,24,88,120,155,88,120,155]
st = set()

res = []

for x in lst:
    if x not in st:
        res.append(x)
        st.add(x)
print(res)