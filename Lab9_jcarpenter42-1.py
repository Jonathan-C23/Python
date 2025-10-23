"""
Match Coins
Jonathan Carpenter
Coin toss game with two players. 
10/22/2025
"""
import random

class Coin:
    def __init__(self):
        self.__amount = 20
        self.__sideup = random.choice(['Heads', 'Tails'])
    
    def toss(self):
        self.__sideup = random.choice(['Heads', 'Tails'])

    def get_sideup(self):
        return self.__sideup
    
    def set_amount(self, change):
        self.__amount += change
    
    def get_amount(self):
        return self.__amount

def main():
    # Create two coin objects for the two players
    player1_coin = Coin()
    player2_coin = Coin()

    print("==== Coin Toss Game ====\nDirections: Two players will both start with 20 coins. \nEach round they both flip a coin, if it is the same \nthen player 1 will get one of player 2's coins, if \nthey're different then player 2 will get one of \nplayer 1's coins\n")

    playing = True

    while playing == True:
        # Toss both players' coin
        player1_coin.toss()
        player2_coin.toss()

        # Get results
        player1_side = player1_coin.get_sideup()
        player2_side = player2_coin.get_sideup()

        # Check if the coins match each other
        coins_match = player1_side == player2_side

        # Update score
        if coins_match:
            # If they match give player 1 player 2's coin
            player1_coin.set_amount(1)
            player2_coin.set_amount(-1)
            result = "matched"
        else:
            # If they don't match then player 2 gets player one's coin
            player2_coin.set_amount(1)
            player1_coin.set_amount(-1)
            result = "didn't match"


        # Print results
        print("\n==== Coin Toss Results ====")
        print(f"Player 1's coin landed as: {player1_side}")
        print(f"Player 2's coin landed as: {player2_side}")
        print(f"Coins {result}!")
        print(f"Player 1's new score: {player1_coin.get_amount()}")
        print(f"Player 2's new score: {player2_coin.get_amount()}")

        # Check if a player has won
        if player1_coin.get_amount() == 0 or player2_coin.get_amount() == 0:
            print("\n Game Over!")
            if player1_coin.get_amount() > player2_coin.get_amount():
                print("Player 1 Wins!")
            else:
                print("Player 2 Wins!")
            break

        # Ask if user wants to play again
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("\n==== Final Results ====")
            print(f"Player 1's coins: {player1_coin.get_amount()}")
            print(f"Player 2's coins: {player2_coin.get_amount()}")
            if player1_coin.get_amount() > player2_coin.get_amount():
                print("Player 1 wins!")
            elif player2_coin.get_amount() < player1_coin.get_amount():
                print("Player 2 wins!")
            else:
                print("It's a tie!")
            break

if __name__ == "__main__":
    main()

   