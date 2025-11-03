import random


def play_game(balance):
  play_again = True

  while play_again:
    print("***********************************")
    bet = input("Please, enter your bet amount: $")

    if bet.isdigit():
      bet = int(bet)
      if bet > balance:
        print("Insufficient funds")

      if bet <= 0:
        print("The bet must be greater than 0")

      balance -= bet

      if balance <= 0:
        play_again = False
        print(f"There are no funds in your account.")

      row = spin_row()
      print("---------------------------------------")
      print(f"{'Spinning...\n':^20}")
      print_row(row)

      payout = get_payout(row, bet)

      if payout > 0:
        print(f"You won ${payout:.2f}")
      else:
        print(f"Sorry, You lost this round")

      balance += payout
      print(f"Your current balance is: ${round(balance, 2):.2f}")

      want_play_again = input("Do you want to play again? (Y/n): ").lower()

      if not want_play_again == "y":
        play_again = False
    else:
      print("***************************************")
      print("Please enter a valid amount")
      print("***************************************")

  return balance


def get_started():
  print("----------------------------------------------------------")
  print(f"{'Welcome to Slots Machine':^57}")
  print(f"{'🍒 🍉 🍋 🔔 ⭐️':^50}")
  print("----------------------------------------------------------")
  print("1. START")
  print("2. DEPOSIT")
  print("3. MY BALANCE")
  print("4. EXIT")


def get_started_error():
  print("***********************************")
  print("Please, Make a deposit to get started!")
  print("***********************************")


def deposit(balance):
  amount = input("Enter the amount to deposit: $")

  if amount.isdigit():
    amount = float(amount)

    if int(amount) < 0:
      print("***********************************")
      print("That is not a valid amount")
      print("***********************************")
      return 0
    else:
      balance += amount

      print("*************************************")
      print(f"You have deposited ${amount:.2f}")
      return balance
  else:
    print("***************************************")
    print("Please enter a valid amount")
    print("***************************************")
    return 0


def show_my_balance(balance):
  print("****************************************")
  print(f"Your balance is: ${round(balance, 2):.2f}")
  print("****************************************")


def exit_display():
  print("****************************************")
  print("Thank you for playing!".upper())
  print("****************************************")


def spin_row():
  symbols = ['🍒', '🍉', '🍋', '🔔', '⭐']
  return [random.choice(symbols) for _ in range(3)]


def print_row(row):
  print("- - - - - - - - - -")
  print(f"{' | '.join(row):^10}")
  print("- - - - - - - - - -")


def get_payout(row, bet):
  if row[0] == row[1] == row[2]:
    if row[0] == "🍒":
      return bet * 3
    elif row[0] == "🍉":
      return bet * 4
    elif row[0] == "🍋":
      return bet * 5
    elif row[0] == "🔔":
      return bet * 10
    elif row[0] == "⭐️":
      return bet * 20
    else:
      return 0
  return 0


def main():
  is_running = True
  balance = 0

  while is_running:
    get_started()

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
      if balance <= 0:
        get_started_error()
        continue

      new_balance = play_game(balance)
      balance = new_balance
    elif choice == "2":
      balance += deposit(balance)
      show_my_balance(balance)
    elif choice == "3":
      show_my_balance(balance)
    elif choice == "4":
      is_running = False
      exit_display()
    else:
      print("***********************************")
      print("Please enter a valid choice")
      print("***********************************")


if __name__ == "__main__":
  main()
