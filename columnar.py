cols = int(input("Give the column count: "))

keys = []
for i in range(cols):
    key = int(input("Enter the key: "))
    keys.append(key)

print(keys)

plainText = input("Enter the plain text: ")
print(len(plainText))

while len(plainText) % cols != 0:
    plainText += ' '

rows = len(plainText) // cols

matrix = []
i = 0
while i < len(plainText):
    j = 0
    tempRow = []
    while j < cols and i < len(plainText):
        tempRow.append(plainText[i])
        j += 1
        i += 1
    matrix.append(tempRow)

print("Matrix:")
print(matrix)

cipherText = ''

key_order = sorted([(k, i) for i, k in enumerate(keys)])

for k, index in key_order:
    for row in matrix:
        cipherText += row[index]

print("Cipher Text:")
print(cipherText)
