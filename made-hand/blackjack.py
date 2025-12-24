"""
Blackjack game 

Authorizer: Aaron Hou 
Date : 16 Dec 2025 
"""
import random, time 

# explain the ruler 
ruler = """Rules:
      Try to get as close to 21 without going over
      Kings, Queens, and Jacks are worth 10 points.
      Aces are worth 1 or 11 points.
      Cards 2 through 10 are worth their face value.
      (H)it to take another card.
      (S)tand to stop taking cards.
      On your first play, you can (D)ouble down to increase your bet
      but must hit exactly one more time before standing.
      In case of a tie, the bet is returned to the player.
      The dealer stops hitting at 17."""



# generate the number and kind 
def pick_card():
    cards = {
        1: "A", 2: "2", 3: "3", 4: "4", 5: "5",
        6: "6", 7: "7", 8: "8", 9: "9", 10: "T",
        11: "J", 12: "Q", 13: "K"
    }
    kinds = { 1:"♣" , 2: "♥" , 3: "♦" , 4: "♠"}
    number = random.randint(1,13)
    kind = random.randint(1,4)

    return number, kinds[kind], cards[number]

# print the shape of card
def card_shape(x = None, y = None):
    
    
    if x is not None and y is not None:
        
        return [ 
                " _____ ", 
                f"|{x:<2}   |", 
                f"|  {y}  |", 
                f"|___{x:>2}|" 
                ]
    else:
        return [ 
                " _____ ", 
                "|#    |", 
                "| #   |", 
                "|___# |" 
                ]
    
    
# calculat totaly money 

def count(cards): 
    values = [] 
    for c in cards: 
        if c in "TJQK": 
            values.append(10) 
        elif c == "A": 
            values.append(11) 
        else: 
            values.append(int(c)) 
        total = sum(values) 
        while total > 21 and 11 in values: 
            total -= 10 
            values[values.index(11)] = 1 
    return total
    
def combine_cards(cards):

    combined = [""] * len(cards[0]) 
    for card in cards:
        for i, line in enumerate(card):
            combined[i] += line + "  "  
    return "\n".join(combined)

def hit(x):
    another_card = pick_card()
    x.append(another_card[2])
    total = count(x)
    return total, another_card 
    
def double_down(bet,x, money):
    if int(bet) * 2 > money:
        print("You dont have enough money")
        total = count(x)
        return bet, total, None, False
    else: 
        bet = int(bet) * 2 
        another_card = pick_card()
        x.append(another_card[2])
        total = count(x)
        return bet, total, another_card, True 
    
def output(bet, dealertotal, dealercar, usertotal, usercard):
    print()
    print("--------------")
    print("bet: ", bet)
    print()
    time.sleep(1)
    print("DEALER: ", dealertotal)
    print(combine_cards(dealercar))
            
    time.sleep(1)        
    print()
    print("PLAYER: ", usertotal)
    print(combine_cards(usercard))
    
        
print(ruler)

#ask the user is join or not 
print()
print("Do you want to experice the most exciting game in the world ? ")
decision = input(" Yes / No : ")

# the user's foundation 
money = 4000        
    
if decision.upper() == "YES":
    
    # print info 
    print("Money: ", money)
    while True : 
        try: 
            bet = input(f"How much do you want to bet? (1 - {money}, QUIT) ")
            
            if bet.upper() == "QUIT":
                print("Thank you for viewing.")
            elif int(bet) > money :
                print("Please bet less or equal your money")
            elif int(bet) <= money and int(bet) > 0:
                
                f_dealer, s_dealer = pick_card(), pick_card()
                f_user, s_user = pick_card(), pick_card()
                    
                # the card info 
                dealer_fc = card_shape(f_dealer[2],f_dealer[1])
                dealer_sc = card_shape(s_dealer[2],s_dealer[1])
                    
                dealerCard = [dealer_fc , dealer_sc]
                dealerCard_hiden = [card_shape(), dealer_sc]
                    
                user_fc = card_shape(f_user[2],f_user[1])
                user_sc = card_shape(s_user[2],s_user[1])
                    
                userCard = [user_fc , user_sc ]
                    
                # total
                listofdealer =[f_dealer[2],s_dealer[2]]
                
                dealer_total = count(listofdealer)
                dealer_hiden_total = "???"
                
                listofuser = [f_user[2], s_user[2]]
                
                user_total = count(listofuser)     
                output(bet, dealer_hiden_total, dealerCard_hiden, user_total, userCard)     
                print()
            
            # make a decision 
                while user_total < 21:
                    choose = input("(A)HIT (B)Stand (C) double down : ")
                    
                    if choose.upper() == "A" :
                        user_total, another_card = hit(listofuser)
                        userCard.append(card_shape(another_card[2],another_card[1]))
                        time.sleep(1)
                    elif choose.upper() == "B" :
                        time.sleep(1)
                        break 
                    elif choose.upper() == "C" :
                        bet, user_total, another_card, result = double_down(bet, listofuser, money)
                        if result:
                            userCard.append(card_shape(another_card[2],another_card[1]))
                            time.sleep(1)
                            break
                        else:
                            continue
                    output(bet, dealer_hiden_total, dealerCard_hiden, user_total, userCard) 
                output(bet, dealer_total, dealerCard,user_total, userCard)
                if user_total <= 21: 
                    while dealer_total < 17 and user_total <= 21 :
                        time.sleep(1)
                        dealer_total,another_card = hit(listofdealer)
                        dealerCard.append(card_shape(another_card[2],another_card[1]))
                        time.sleep(1)
                        output(bet, dealer_total, dealerCard, user_total, userCard)
                
                
                if user_total > 21 :
                    time.sleep(2)                    
                    print("You lose.")
                    money -= int(bet) 
                    print("Money: ", money)
                elif dealer_total > 21: 
                    time.sleep(2)
                    print("You Win !!")
                    money += int(bet)
                    print("Money: ", money)
                elif dealer_total > user_total:
                    time.sleep(2)                    
                    print("You lose.")
                    money -= int(bet) 
                    print("Money: ", money)
                elif user_total > dealer_total: 
                    time.sleep(2)
                    print("You Win !!")
                    money += int(bet)
                    print("Money: ", money)
                elif user_total == dealer_total:
                    time.sleep(2)
                    print("Tie")
                    print("Money: ", money)
            
                    
                if money > 0 :
                    continue
                else:
                    time.sleep(2)
                    print("You are bankrupt. Game over ! ")
                    break 
        except Exception as e: 
            print("Error: ", e)
             
                        
                
            
    
elif decision.upper() == "NO":
    print("Thank you for reading the ruler, Hope see you next time ")
