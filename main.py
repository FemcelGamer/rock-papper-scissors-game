def main():
			#приветствие
			print('Hello, user. Here''s the rules: you have 3 attempts afore defeat. Choose wisely and destroy the enemy. Your units: grunt Rock, sergeunt Scissors and captain Papper')
			#юзеры
			first_combatmant = input('Choose the first challenger. Thine name is: ')
			second_combatmant = input('Choose the second challenger. Thine name is: ')
			
			#каунтеры очков для победы
			score_first = 0
			score_second = 0
			#цикл проходится по трем попыткам для выяснения победителя
			for i in range(3):
					print('To choose grunt Rock agaisnt the enemy, type 1. For Scissors and Papper type 2 and 3 respectively.')
					try:
						first_gesture = int(input('First player, type your unit: '))
						second_gesture = int(input('Second player, type your unit: '))
						if first_gesture == 1:
								if second_gesture == 2:
										score_first += 1
										print(f"Round {i+1}:  The winner is {first_combatmant}!")
								elif second_gesture == 3:
										score_second += 1
										print(f"Round {i+1}:  The winner is {second_combatmant}!")
								elif second_gesture == 1:
												print('Stalemate!')
						if first_gesture == 2:
								if second_gesture == 1:
									score_second += 1
									print(f"Round {i+1}:  The winner is {second_combatmant}!")
								elif second_gesture == 3:
										score_first += 1
										print(f"Round {i+1}:  The winner is {first_combatmant}!")
								elif second_gesture == 2:
												print('Stalemate!')
						if first_gesture == 3:
							if second_gesture == 1:
								score_first += 1
								print(f"Round {i+1}:  The winner is {first_combatmant}!")
							elif second_gesture == 2:
									score_second += 1
									print(f"Round {i+1}:  The winner is {second_combatmant}!")
							elif second_gesture == 3:
											print('Stalemate!')
					except ValueError:
						print("Invalid input! Please enter numbers only.")
						continue
			if score_second < score_first:
				print(f'The winner is: {first_combatmant} with a score of {score_first}')
			else:
				print(f'The winner is: {second_combatmant} with a score of {score_second}')

if __name__ == "__main__":
			main()