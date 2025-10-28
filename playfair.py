def playfair_encrypt(plaintext, key):
    key = key.replace("J", "I").upper()
    plaintext = plaintext.replace("J", "I").upper()

    matrix = []
    for c in key:
        if c not in matrix and c.isalpha():
            matrix.append(c)
    for c in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c not in matrix:
            matrix.append(c)

    def chunker(seq, size):
        return [seq[pos:pos + size] for pos in range(0, len(seq), size)]

    matrix_5x5 = chunker(matrix, 5)
    pairs = []
    i = 0
    while i < len(plaintext):
        a = plaintext[i]
        b = 'X'
        if i + 1 < len(plaintext):
            b = plaintext[i + 1]
            if a == b:
                b = 'X'
            else:
                i += 1
        pairs.append(a + b)
        i += 1

    cipher = ''
    for pair in pairs:
        a, b = pair[0], pair[1]
        row1, col1, row2, col2 = 0, 0, 0, 0
        for row in range(5):
            for col in range(5):
                if matrix_5x5[row][col] == a:
                    row1, col1 = row, col
                if matrix_5x5[row][col] == b:
                    row2, col2 = row, col
        if row1 == row2:
            cipher += matrix_5x5[row1][(col1 + 1) % 5]
            cipher += matrix_5x5[row2][(col2 + 1) % 5]
        elif col1 == col2:
            cipher += matrix_5x5[(row1 + 1) % 5][col1]
            cipher += matrix_5x5[(row2 + 1) % 5][col2]
        else:
            cipher += matrix_5x5[row1][col2]
            cipher += matrix_5x5[row2][col1]

    return cipher


def playfair_decrypt(ciphertext, key):
    key = key.replace("J", "I").upper()
    ciphertext = ciphertext.replace("J", "I").upper()

    matrix = []
    for c in key:
        if c not in matrix and c.isalpha():
            matrix.append(c)
    for c in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c not in matrix:
            matrix.append(c)

    def chunker(seq, size):
        return [seq[pos:pos + size] for pos in range(0, len(seq), size)]

    matrix_5x5 = chunker(matrix, 5)
    pairs = chunker(ciphertext, 2)
    plain = ''

    for pair in pairs:
        a, b = pair[0], pair[1]
        row1, col1, row2, col2 = 0, 0, 0, 0
        for row in range(5):
            for col in range(5):
                if matrix_5x5[row][col] == a:
                    row1, col1 = row, col
                if matrix_5x5[row][col] == b:
                    row2, col2 = row, col
        if row1 == row2:
            plain += matrix_5x5[row1][(col1 - 1) % 5]
            plain += matrix_5x5[row2][(col2 - 1) % 5]
        elif col1 == col2:
            plain += matrix_5x5[(row1 - 1) % 5][col1]
            plain += matrix_5x5[(row2 - 1) % 5][col2]
        else:
            plain += matrix_5x5[row1][col2]
            plain += matrix_5x5[row2][col1]

    return plain
