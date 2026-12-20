import random

def start_game():
    return random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])
def convert_ace(hand):
    try:
        if sum(hand) > 21 or sum(hand) > 21:
            hand[hand.index(11)] = 1
    except ValueError:
        pass
def calculate_score(player_hand, dealer_hand):
    convert_ace(player_hand)
    convert_ace(dealer_hand)
    return[sum(player_hand),sum(dealer_hand)]
def compare_results(player, dealer):
    print("--- Итоги ---")
    if player > 21:
        print("У вас перебор. Вы проиграли")
    elif dealer > 21:
        print("У дилера перебор. Вы выйграли")
    elif player > dealer:
        print("Вы выйграли")
    elif dealer > player:
        print("Вы проиграли")
    else:
        print("Ничья")
def play_blackjack():
    print("--- Начало игры ---")
    player_card = [start_game(), start_game()]
    dealer_card = [start_game(), start_game()]
    scores = calculate_score(player_card, dealer_card)
    print(f"Ваши карты: {player_card}, текущий счет: {scores[0]}")
    print(f"Первая карта дилера: {dealer_card[0]}")
    play = input("Введите 'y', чтобы взять карту, или 'n' чтобы остановиться: ")
    while play == "y":
        player_card.append(start_game())
        scores = calculate_score(player_card, dealer_card)
        print(f"Ваши карты : {player_card}, текущий счет: {scores[0]}")
        if scores[0] > 21:
            print("Перебор!")
        play = input("Введите 'y', чтобы взять карту, или 'n' чтобы остановиться: ")
    play == "n"
    dealer_card.append(start_game())
    scores = calculate_score(player_card, dealer_card)
    print(f"Карты дилера : {dealer_card}, текущий счет: {scores[1]}")
    if scores[1] > 21:
        print("Перебор!")
    
    print(f"Итоговая рука игрока: {player_card}, счет: {scores[0]}")
    print(f"Итоговая рука дилера: {dealer_card}, счет {scores[1]}")
    compare_results(scores[0], scores[1])
play_blackjack()  