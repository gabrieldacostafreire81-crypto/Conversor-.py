real = float(input('digite quanto voce tem em reais: RS$ '))
dolar = float(input('digite a cotação do dolar hoje: US$ '))
euro = float(input('digite a cotação do euro hoje: € '))


CONVERSÃO = real / dolar
CONVERSÃO2 = real / euro

print(f'com RS$ {real:.2f} voce pode comprar US$ {CONVERSÃO:.2f}')
print(f'com RS$ {real:.2f} voce pode comprar € {CONVERSÃO2:.2f}')

