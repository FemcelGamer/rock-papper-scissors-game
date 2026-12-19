def main():
			#приветствие
			print('Hello, user. Here''s the rules: you have 3 attempts afore defeat. Choose wisely and destroy the enemy. Your units: grunt Rock, sergeunt Scissors and captain Paper')
			#юзеры
			first_combatmant = input('Choose the first challenger. Thine name is: ')
			second_combatmant = input('Choose the second challenger. Thine name is: ')

			#наши жесты
			available_gestures = ("", "Rock", "Scissors", "Paper")
			wincon = ((1, 2), (2, 3), (3, 1))
			
			#каунтеры очков для победы
			score_first = 0
			score_second = 0
			#цикл проходится по трем попыткам для выяснения победителя
			for i in range(1, 4):
					print('To choose grunt Rock agaisnt the enemy, type 1. For Scissors and Paper type 2 and 3 respectively.')
					
					while True:
						try:

							first_gesture = int(input('First player, type your unit: '))
						
							if first_gesture in (1, 2, 3):
								break
							
							print("Invalid input! Please choose 1, 2, or 3.")

						except ValueError:
							print("Invalid input! Please enter numbers only.")
							continue

					while True:
						try:
							second_gesture = int(input('Second player, type your unit: '))

							if second_gesture in (1, 2, 3):
								break
							print("Invalid input! Please choose 1, 2, or 3.")

						except ValueError:
							print("Invalid input! Please enter numbers only.")
							continue

					if first_gesture == second_gesture:
							print('Stalemate!')

					if (first_gesture, second_gesture) in wincon:
						score_first += 1
						print(f"Round {i}:  The winner is {first_combatmant}!")
					else:
						score_second += 1
						print(f"Round {i}:  The winner is {second_combatmant}!")

			if score_second < score_first:
				print(f'The winner is: {first_combatmant} with a score of {score_first}')
			else:
				print(f'The winner is: {second_combatmant} with a score of {score_second}')

if __name__ == "__main__":
			main()