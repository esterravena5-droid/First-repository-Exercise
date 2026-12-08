soma = 0
recebidos = 0
perdidos = 0
minimo = None
maximo = None

for i in range(1, 11):
    valor = int(input(f"Amostra {i}: "))
    while valor < -1:
        print("Valor inválido! Insira novamente.")
        valor = int(input(f"Amostra {i}: "))

    if valor == -1:
        perdidos += 1
    else:
        soma += valor
        recebidos += 1
        if minimo is None or valor < minimo:
            minimo = valor
        if maximo is None or valor > maximo:
            maximo = valor

taxa_perda = (perdidos / 10) * 100

print("\n--- RELATÓRIO DE MONITORIZAÇÃO DE REDE ---")
print(f"Pacotes enviados: 10 | Perdidos: {perdidos} ({taxa_perda:.0f}%)")

if recebidos == 0:
    print("Nenhum pacote recebido.")
    print("Estado da Ligação: CRÍTICO (perda total de pacotes)")
else:
    media = soma / recebidos
    jitter = maximo - minimo

    print(f"Latência Mínima: {minimo} ms")
    print(f"Latência Máxima: {maximo} ms")
    print(f"Latência Média: {media:.1f} ms")

    if taxa_perda > 20 or media > 150:
        print("Estado da Ligação: CRÍTICO")
    elif 50 <= media <= 150 or jitter > 60 or perdidos > 0:
        print(f"Estado da Ligação: INSTÁVEL (Variação: {jitter} ms)")
    else:
        print("Estado da Ligação: SAUDÁVEL")
