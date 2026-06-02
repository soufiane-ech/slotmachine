import random

# Game configuration constants
MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

# Symbol distribution on the slot machine
symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D":8
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D":2
}


def check_winnings(columns, lines, bet, values):
    # Check each line for matching symbols and calculate winnings
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            # If all symbols match on this line, add to winnings
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    
    return winnings, winning_lines
    

def get_slot_machine_spine(rows, cols, symbols):
    # Create a list of all symbols based on their frequency
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    
    # Generate random columns for the slot machine
    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)   
            
        columns.append(column)
        
    return columns



def print_slot_machine(columns):
    # Print slot machine rows with separators
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i!= len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
               
        print()
                


def deposit():
    # Validate and collect initial deposit amount
    while True:
        amount = input("what would you like to deposit ? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else: 
                print("amount must be greater tha 0")
        else:
            print("please enter a number")
    return amount



def get_number_of_lines():
    # Get number of lines to bet on
    while True:
        lines = input("enter the number of lines to bet on (1 - " + str(MAX_LINES) + ")? ")
        if lines.isdigit():
            lines = int(lines)
            if lines >= 1 and lines <= MAX_LINES:
                break
            else: 
                print("lines must be between 0 and ",MAX_LINES)
        else:
            print("please enter a number")
    return lines



def get_bet():
    # Get bet amount per line within valid range
    while True:
        amount = input("what would you like to bet on each line ? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else: 
                print(f"amount must be between ${MIN_BET} - ${MAX_BET}")
        else:
            print("please enter a number")
    return amount
    

def spin(balance):
    # Get player's line selection
    lines = get_number_of_lines()
    
    # Validate and collect bet amount
    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print(f"you do not have enough to bet that amount, your current balance is: ${balance}")
        else:
            break
        
    print(f"you are betting ${bet} on {lines} lines. total bet is equal to : ${total_bet}")
    
    # Generate and display slot machine results
    slots = get_slot_machine_spine(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    
    # Check for winning combinations and display results
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"you won ${winnings}")
    print(f"you won on : ", *winning_lines)
    
    # Return net result (winnings - total bet)
    return winnings - total_bet


def main():
    # Get initial deposit and start game loop
    balance = deposit()
    
    # Game loop - continue until player quits
    while True:
        print(f"current balance is ${balance}")
        answer = input("press enter to play (q to quit)")
        
        # Exit game if player types 'q'
        if answer == "q":
            break
        
        # Execute spin and update balance
        balance += spin(balance)
    
    # Display final balance when game ends
    print(f"you left with ${balance}")
        
        
# Start the game
main()
    
