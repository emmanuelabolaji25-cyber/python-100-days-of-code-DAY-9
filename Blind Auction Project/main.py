# Import the logo from the art.py file in your folder structure
from art import logo


# TODO-4: Compare bids in dictionary
def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""

    # Loop through the dictionary keys (the bidders' names)
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"The winner is {winner} with a bid of ${highest_bid}")


# Display the ASCII art banner at the start of the program
print(logo)
print("Welcome to the secret auction program.")

# TODO-2: Save data into dictionary {name: price}
bids = {}
continue_bidding = True

while continue_bidding:
    # TODO-1: Ask the user for input
    name = input("What is your name?: ")
    # Hint 2: Convert the string input to an integer
    price = int(input("What's your bid?: $"))

    # Save key-value pairs into the dictionary
    bids[name] = price

    # TODO-3: Whether if new bids need to be added
    should_continue = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

    if should_continue == "no":
        continue_bidding = False
        # Call the comparison function when the auction ends
        find_highest_bidder(bids)
    elif should_continue == "yes":
        # Clearing the Output: scroll old inputs away so the next person can't see them
        print("\n" * 20)



