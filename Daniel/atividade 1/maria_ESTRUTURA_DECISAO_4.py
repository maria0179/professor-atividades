# Programa para verificar se uma letra é vogal ou consoante

letra = input("Digite uma letra: ").strip().lower()

if len(letra) != 1 or not letra.isalpha():
    print("Entrada inválida. Digite apenas uma letra.")
elif letra in "aeiou":
    print("A letra é uma vogal.")
else:
    print("A letra é uma consoante.")
