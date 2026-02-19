def colered(seq):
    bcolors = {
        'A' : '\033[92m',
        'C' : '\033[94m',
        'G' : '\033[93m',
        'T' : '\033[91m',
        'U' : '\033[91m',
        'reset' : '\033[0;0m'
    }

    tempstr = ""

    for nuc in seq:
        if nuc in bcolors:
            tempstr += bcolors[nuc] + nuc
        else:
            tempstr += bcolors['reset'] + nuc
    return tempstr + '\033[0;0m'    