import random
import time
import sys

def clear_console():
    # Clear console based on OS
    if sys.platform.startswith('win'):
        import os
        os.system('cls')
    else:
        import os
        os.system('clear')

def print_header():
    print("=" * 40)
    print("      🎮 JOKENPÔ - PEDRA, PAPEL E TESOURA 🎮")
    print("=" * 40)
    print()

def get_user_choice():
    choices = {"1": "Pedra 🪨", "2": "Papel 📄", "3": "Tesoura ✂️"}
    while True:
        print("Escolha sua jogada:")
        for key, value in choices.items():
            print(f"  [{key}] {value}")
        print("  [Q] Sair do Jogo")
        
        choice = input("\nDigite sua opção: ").strip().lower()
        
        if choice == 'q':
            return 'quit'
        if choice in choices:
            return choices[choice]
        print("\n❌ Opção inválida! Tente novamente.\n")

def get_computer_choice():
    choices = ["Pedra 🪨", "Papel 📄", "Tesoura ✂️"]
    return random.choice(choices)

def determine_winner(user, computer):
    if user == computer:
        return "Empate! 🤝"
    
    # User wins conditions
    if (user == "Pedra 🪨" and computer == "Tesoura ✂️") or \
       (user == "Papel 📄" and computer == "Pedra 🪨") or \
       (user == "Tesoura ✂️" and computer == "Papel 📄"):
        return "Você Venceu! 🎉"
    
    return "O Computador Venceu! 🤖"

def main():
    user_score = 0
    computer_score = 0
    
    while True:
        clear_console()
        print_header()
        print(f"Placar: Você {user_score}  vs  {computer_score} Computador")
        print("-" * 40 + "\n")
        
        user_choice = get_user_choice()
        
        if user_choice == 'quit':
            print("\nObrigado por jogar! Até a próxima! 👋")
            break
            
        computer_choice = get_computer_choice()
        
        print("\nJO...")
        time.sleep(0.5)
        print("QUEN...")
        time.sleep(0.5)
        print("PÔ! 💥\n")
        
        print(f"Sua jogada:      {user_choice}")
        print(f"Computador:      {computer_choice}")
        print("-" * 20)
        
        result = determine_winner(user_choice, computer_choice)
        print(f"\n✨ {result} ✨\n")
        
        if "Você Venceu" in result:
            user_score += 1
        elif "Computador Venceu" in result:
            computer_score += 1
            
        input("Pressione ENTER para continuar...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nJogo encerrado. Até logo! 👋")
        sys.exit()
