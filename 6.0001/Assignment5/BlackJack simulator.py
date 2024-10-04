import random

deck = [11,2,3,4,5,6,7,8,9,10,10,10,10]
leave_table = False

while not leave_table:
  player_cards = list()
  dealer_cards = list()
  stop = False
  bust = False
  rounds = 0
  while not stop:
    dealt_card_player = random.choice(deck)
    if rounds == 0:
      dealt_card_dealer = random.choice(deck)
      dealer_cards.append(dealt_card_dealer)
    
    player_cards.append(dealt_card_player)
    

    while sum(player_cards) > 21:
      if 11 in player_cards:
        idx = player_cards.index(11)
        player_cards.pop(idx)
        player_cards.insert(idx,1)
      else:
        bust = True
        stop = True
        break
      
    if bust:
      break

    print(f"{player_cards}\nPlayer sum is {sum(player_cards)}")
    if rounds == 0:
      print(dealer_cards[0:1])

    choice = input("Do you want to stop (y/n):? ")

    if choice == "y":
      stop = True
      print()
    else:
      rounds += 1
      print()

  
  if bust:
    print(f"You are bust!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")
  else:
      dealer_bust = False
      dealer_stop = False
      while not dealer_stop:
        if sum(dealer_cards) >= sum(player_cards):
          dealer_stop = True
          break
        while sum(dealer_cards) < sum(player_cards):
          dealt_card_dealer = random.choice(deck)
          dealer_cards.append(dealt_card_dealer)

          while sum(dealer_cards) > 21:
            if 11 in dealer_cards:
              idx = dealer_cards.index(11)
              dealer_cards.pop(idx)
              dealer_cards.insert(idx,1)
            else:
              dealer_bust = True
              dealer_stop = True
              break

          if dealer_bust:
            break

      if dealer_bust:
        if sum(player_cards) == 21:
          print(f"Blackjack!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")
        else:
          print(f"you win!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")
      elif sum(player_cards) < sum(dealer_cards):
        print(f"The house wins!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")
      elif sum(player_cards) == 21 and sum(dealer_cards) == 21:
        print(f"The house wins!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")
      elif sum(player_cards) == 21 and sum(dealer_cards) != 21: 
        print(f"Blackjack!\n{player_cards}\nPlayer sum is {sum(player_cards)}\n\n{dealer_cards}\nDealer sum is {sum(dealer_cards)}")  
  
  
  get_out = input("Would you like to leave the table (y/n): ")
  if get_out == "y":
    leave_table = True
    print("Thank you, come again!")
  else:
    print()
  
