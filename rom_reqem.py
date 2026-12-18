rom_reqemler = [
    (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
    (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'),
    (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
]


def rom_reqeme_cevir(eded):
    netice = ''
    for deyer, herf in rom_reqemler:
        while eded >= deyer:
            netice += herf
            eded -= deyer
    return netice


eded = int(input('Ededi daxil edin (1-3999): '))

if 1 <= eded <= 3999:
    print(eded, '=', rom_reqeme_cevir(eded))
else:
    print('Eded 1 ile 3999 arasinda olmalidir')
