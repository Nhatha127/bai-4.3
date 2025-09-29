

p, q = 17, 23
n = p * q                
phi = (p - 1) * (q - 1)  
e = 5                    
P = "NguyenNhatHa"
ascii_values = [ord(ch) for ch in P]
cipher_values = [pow(m, e, n) for m in ascii_values]

print("Plaintext:", P)
print("ASCII values:", ascii_values)

