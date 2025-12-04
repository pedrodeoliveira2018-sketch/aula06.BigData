for m in range(10):
    total = 0
    
    for n in range(4):
        notas = float(input('informe o valor da notas : '))
        total = total + notas
    
    media = total / 4 

    if media >= 7 :
        (print(f'voce esta aprvado :{media}'))
    elif media >= 5 < 7 :
        print('voce esta de recuperação')
    elif media < 5 :
        print('voce esta reprovado !')
    else :
        print('voce erro ate as ordens !')