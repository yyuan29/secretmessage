def crackcode(filename):
    f = open(filename, 'br')
    bs = f.read()
    try:
        text = bs.decode('cp500')
        print('cp500')
    except UnicodeDecodeError:
        text = bs.decode('cp500')
        print('cp500')
    return text

