import random

class Game:
    def __init__ (self):
        size_input = input("Podaj rozmiar planszy (x y) (np. 5 5): ")
        self.x, self.y = self.parse_size(size_input)
        self.map = [['_' for _ in range(self.x)] for _ in range(self.y)]
        self.player_pos = [random.randint(0, self.x-1), random.randint(0, self.y-1)]
        self.treasure_pos = [random.randint(0, self.x-1), random.randint(0, self.y-1)]
        while True:
            if self.treasure_pos == self.player_pos:
                self.treasure_pos = [random.randint(0, self.x-1), random.randint(0, self.y-1)]
            else:
                break
        self.map[self.player_pos[0]][self.player_pos[1]] = 'P'
        self.map[self.treasure_pos[0]][self.treasure_pos[1]] = '_' #'_' #'T'
        self.move_counter = 0

    def parse_size(self, size_str):
        try:
            x_str, y_str = size_str.split(' ')
            x, y = int(x_str), int(y_str)
            if x <= 0 or y <= 0:
                raise ValueError
            return x, y
        except ValueError:
            print("Złe dane. Musisz podać intiger dodatni oddzielony spacja (np. 5 5).")
            return self.parse_size(input("Jeszcze raz: "))

    def display_map(self):
        for row in self.map:
            print('|'.join(row))
        print("\n")

    def distance(self):
        player_x, player_y = self.player_pos
        treasure_x, treasure_y = self.treasure_pos
        return abs(player_x - treasure_x) + abs(player_y - treasure_y)

    def move(self, direction):
        # Wyczyść obecną pozycję
        self.map[self.player_pos[0]][self.player_pos[1]] = '_'
        
        # zapisanie dystansu przed ruchem
        old_distance = self.distance()

        # Aktualizacja ruchu usera
        if direction == "góra" or direction == "w":
            if self.player_pos[0] > 0:
                self.player_pos[0] -= 1
            else:
                print("Przekroczene granicy mapy. Ruch niedozwolony!")
        elif direction == "dół" or direction == "s":
            if self.player_pos[0] < self.x - 1:
                self.player_pos[0] += 1
            else:
                print("Przekroczene granicy mapy. Ruch niedozwolony!")
        elif direction == "lewo" or direction == "a":
            if self.player_pos[1] > 0:
                self.player_pos[1] -= 1
            else:
                print("Przekroczene granicy mapy. Ruch niedozwolony!")
        elif direction == "prawo" or direction == "d":
            if self.player_pos[1] < self.y - 1:
                self.player_pos[1] += 1
            else:
                print("Przekroczene granicy mapy. Ruch niedozwolony!")                
            
        # Aktualizacja pozycji usera
        self.map[self.player_pos[0]][self.player_pos[1]] = 'P'
        
        # zwieksznie counter ruchu uzytkoniwka
        self.move_counter += 1

        # zapisanie nowego dystansu
        new_distance = self.distance()

        # sprawdzenie czy skarb zostal odnaleziony
        if self.player_pos == self.treasure_pos:
            return True
        else:
            if new_distance < old_distance:
                print("Zbliżyłeś się do skarbu.")
            elif new_distance > old_distance:
                print("Oddaliłeś się od skarbu.")
            else:
                print("Jesteś w takiej samej odległosci do skarbu co przed ruchem.")
        return False

    def play(self):
        print("Start gry!")
        print(f"Twoje położenie: {self.player_pos}")
        
        while True:
            self.display_map()
            move = input("Wpisz kierunek ruchu (góra/dół/lewo/prawo): ").lower()
            
            if move == 'exit':
                print("Dzięki za gre!")
                break
                
            if move in ['góra', 'dół', 'lewo', 'prawo', 'w', 's', 'a', 'd']:
                if self.move(move):
                    self.display_map()
                    print(f"Gratulacje! Znalazłeś skarb w {self.treasure_pos}!")
                    print(f"Łącznie wykonałes {self.move_counter} ruchów.")
                    break
            else:
                print("Zły kierunek! Dozwolne: 'góra', 'dół', 'lewo', 'prawo")

if __name__ == "__main__":
    game = Game()
    game.play()