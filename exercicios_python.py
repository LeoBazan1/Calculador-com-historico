historico = []
operacao = {
    "operacao": "",
    "numero1": "",
    "numero2": "",
    "resultado": ""
}


while True:
    print("Bem vindo ao menu!")
    print("1 - Soma")
    print("2 - Subtracao")
    print("3 - Divisão")
    print("4 - Multiplicacao")
    print("5 - Ver historico")

    opcao = input("Qual a opcao: (Digite 'sair' para fechar o programa)").strip().upper()

    if opcao == "1":
        numero1 = int(input("1º numero a somar: "))
        numero2 = int(input("Segundo numero a somar: "))
        resultado = numero1 + numero2
        print(f"O resultado da soma é {resultado:.2f}")
        historico.append({
            "operacao": "Soma",
            "numero1": numero1,
            "numero2": numero2,
            "resultado": resultado})

    elif opcao == "2":
        numero1 = int(input("1º numero a subtrair: "))
        numero2 = int(input("Segundo numero a subtrair: "))
        resultado = numero1 - numero2
        print(f"O resultado da subtracao é {resultado:.2f}")
        historico.append({
            "operacao": "Subtração",
            "numero1": numero1,
            "numero2": numero2,
            "resultado": resultado})

    elif opcao == "3":
        numero1 = int(input("1º numero a dividir: "))
        numero2 = int(input("Segundo numero a dividir: "))
        resultado = numero1 / numero2
        print(f"O resultado da divisao é {resultado:.2f}")
        historico.append({
            "operacao": "Divisão",
            "numero1": numero1,
            "numero2": numero2,
            "resultado": resultado})
    elif opcao == "4":
        numero1 = int(input("1º numero a multiplicar: "))
        numero2 = int(input("Segundo numero a multiplicar: "))
        resultado = numero1 * numero2
        print(f"O resultado da multiplicacao é {resultado:.2f}")
        historico.append({
            "operacao": "Multiplicação",
            "numero1": numero1,
            "numero2": numero2,
            "resultado": resultado})
    elif opcao == "SAIR":
        break
    elif opcao == "5":
        print("\n=== Histórico de operações ===")
        if not historico:
            print("Nenhuma operação realizada ainda.")
        else:
            for item in historico:
                print(f"Operação {item['operacao']}: {item['numero1']} e {item['numero2']} -> Resultado = {item['resultado']:.2f}")
