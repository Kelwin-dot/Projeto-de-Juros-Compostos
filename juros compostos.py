import numpy as np
import matplotlib.pyplot as plt
import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    limpar_tela()
    
    capital = float(input("Digite o valor da fatura não paga (R$): "))
    meses = int(input("Digite o tempo previsto de atraso (em meses): "))

    taxa_bb = 0.1314       
    taxa_bradesco = 0.1377 
    taxa_itau = 0.1425     

    tempo = np.arange(0, meses + 1)

    montante_bb = capital * (1 + taxa_bb) ** tempo
    montante_bradesco = capital * (1 + taxa_bradesco) ** tempo
    montante_itau = capital * (1 + taxa_itau) ** tempo

    print("\n" + "=" * 65)
    print(f"{'Mês':<5} | {'Banco do Brasil':<16} | {'Bradesco':<16} | {'Itaú':<16}")
    print("-" * 65)
    
    for i in range(1, meses + 1):
        print(f"{i:<5} | R$ {montante_bb[i]:<13.2f} | R$ {montante_bradesco[i]:<13.2f} | R$ {montante_itau[i]:<13.2f}")
    
    print("=" * 65 + "\n")

    print(f"--- Resumo após {meses} meses ---")
    print(f"Banco do Brasil: R$ {montante_bb[-1]:.2f}")
    print(f"Bradesco: R$ {montante_bradesco[-1]:.2f}")
    print(f"Itaú: R$ {montante_itau[-1]:.2f}\n")

    plt.figure(figsize=(10, 6))

    plt.plot(tempo, montante_bb, label="Banco do Brasil (13,14% a.m.)", color="blue", marker="o")
    plt.plot(tempo, montante_bradesco, label="Bradesco (13,77% a.m.)", color="red", marker="s")
    plt.plot(tempo, montante_itau, label="Itaú (14,25% a.m.)", color="orange", marker="^")

    plt.title("Evolução da Dívida: Rotativo do Cartão de Crédito", fontsize=14)
    plt.xlabel("Tempo em Atraso (Meses)", fontsize=12)
    plt.ylabel("Montante Devido (R$)", fontsize=12)

    plt.xticks(tempo)
    
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.7)

    plt.tight_layout()
    plt.show()
    
    continuar = input("Deseja realizar outro cálculo? (s/n): ").strip().lower()
    if continuar != "s":
        break