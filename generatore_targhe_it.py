alphabet = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
n1, n2, n3 = 0, 0, 0
l1, l2, l3, l4 = 0, 0, 0, 0
counter = 0

while True:
    counter += 1
    print(f"{alphabet[l1]} {alphabet[l2]} {n1} {n2} {n3} {alphabet[l3]} {alphabet[l4]}  {counter:,}")
    n3 += 1
    if n3 > 9:
        n3 = 0
        n2 += 1
    if n2 > 9:
        n2 = 0
        n1 += 1
    if n1 > 9:
        n1 = 0
        l4 += 1
    if l4 > len(alphabet) -1:
        l4 = 0
        l3 += 1
    if l3 > len(alphabet) -1:
        l3 = 0
        l2 += 1
    if l2 > len(alphabet) -1:
        l2 = 0
        l1 += 1
    if l1 > len(alphabet) -1:
        print(f"Total: {counter:,}")
        break