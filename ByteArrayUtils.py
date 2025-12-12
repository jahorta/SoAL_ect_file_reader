
def getWord(file, pos, out='int'):
    posByte1 = file[pos]
    posByte2 = file[pos + 1]
    posByte3 = file[pos + 2]
    posByte4 = file[pos + 3]
    word = posByte1 * 16777216 + posByte2 * 65536 + posByte3 * 256 + posByte4
    if out == 'int':
        return word
    if out == 'hex':
        return hex(word)


def getHalf(file, pos, out='int'):
    posByte1 = file[pos]
    posByte2 = file[pos + 1]
    half = posByte1 * 256 + posByte2
    if out == 'int':
        return half
    if out == 'hex':
        return hex(half)


def getByte(file, pos, out='int'):
    byte = file[pos]
    if out == 'int':
        return byte
    if out == 'hex':
        return hex(byte)


def getString(file, pos, len):
    i = 0
    string = ''
    while i < len:
        currentChar = chr(file[pos + i])
        string += currentChar
        i += 1
    return string


def deriveStringLength(file, pos, terminator=0):
    currentCharIndex = pos
    currentChar = file[currentCharIndex]
    if currentChar == terminator:
        return -1
    len = 0
    while not currentChar == terminator:
        len += 1
        currentCharIndex += 1
        currentChar = file[currentCharIndex]
    return len