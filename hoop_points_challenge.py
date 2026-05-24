class Player:
    def __init__(
        self,
        name: str,
        total_possible_score: int,
        total_two_point_shots: int,
        total_three_point_shots: int,
    ):
        self.name = name
        self.score = 0
        self.total_possible_score = total_possible_score
        self.total_two_point_shots = total_two_point_shots
        self.total_three_point_shots = total_three_point_shots
        self.shots_attempted = 0
        self.shots_made = 0
        self.made_two_pointers = 0
        self.made_three_pointers = 0
        self.shot_results = []

    def record_shot(
        self,
        shot_number: int,
        spot_name: str,
        court_angle,
        points: int,
        perfect_power: int,
        perfect_arc: int,
        power: int,
        arc: int,
        made: bool,
        feedback: str,
    ):
        self.shots_attempted += 1

        if made:
            self.shots_made += 1
            self.score += points

            if points == 2:
                self.made_two_pointers += 1
            elif points == 3:
                self.made_three_pointers += 1

        self.shot_results.append(
            {
                "shot_number": shot_number,
                "spot_name": spot_name,
                "court_angle": court_angle,
                "points": points,
                "perfect_power": perfect_power,
                "perfect_arc": perfect_arc,
                "power": power,
                "arc": arc,
                "made": made,
                "feedback": feedback,
            }
        )

    def get_score_display(self) -> str:
        return f"{self.score}/{self.total_possible_score}"

    def get_shooting_percentage(self) -> float:
        if self.shots_attempted == 0:
            return 0
        return self.shots_made / self.shots_attempted * 100

    def show_summary(self):
        print(f"Player: {self.name}")
        print(f"Score: {self.get_score_display()}")
        print(f"Shots Made: {self.shots_made}/{self.shots_attempted}")
        print(f"2-point shots made: {self.made_two_pointers}/{self.total_two_point_shots}")
        print(f"3-point shots made: {self.made_three_pointers}/{self.total_three_point_shots}")
        print(f"Shooting Percentage: {self.get_shooting_percentage():.1f}%")
        print("Shot History:")

        for result in self.shot_results:
            status = "Made" if result["made"] else "Missed"

            print(
                f"Shot {result['shot_number']} - "
                f"{result['spot_name']} - "
                f"{status} - "
                f"Power: {result['power']}, "
                f"Arc: {result['arc']}, "
                f"Feedback: {result['feedback']}"
            )


class Game:
    def __init__(self):
        self.players = []
        self.total_shots = 12
        self.success_margin = 5

        self.min_power_input = 0
        self.max_power_input = 200
        self.min_arc_input = 0
        self.max_arc_input = 90

        self.high_score_file = "high_scores.txt"

        self.shooting_spots = [
            {
                "shot_number": 1,
                "name": "Left upper lane spot",
                "court_angle": -70,
                "points": 2,
                "perfect_power": 52,
                "perfect_arc": 61,
            },
            {
                "shot_number": 2,
                "name": "Left high lane spot",
                "court_angle": -55,
                "points": 2,
                "perfect_power": 56,
                "perfect_arc": 63,
            },
            {
                "shot_number": 3,
                "name": "Left middle lane spot",
                "court_angle": -40,
                "points": 2,
                "perfect_power": 60,
                "perfect_arc": 65,
            },
            {
                "shot_number": 4,
                "name": "Left low lane spot",
                "court_angle": -25,
                "points": 2,
                "perfect_power": 64,
                "perfect_arc": 67,
            },
            {
                "shot_number": 5,
                "name": "Left corner of the key",
                "court_angle": -15,
                "points": 2,
                "perfect_power": 66,
                "perfect_arc": 68,
            },
            {
                "shot_number": 6,
                "name": "Free throw line",
                "court_angle": 0,
                "points": 2,
                "perfect_power": 70,
                "perfect_arc": 70,
            },
            {
                "shot_number": 7,
                "name": "Right corner of the key",
                "court_angle": 15,
                "points": 2,
                "perfect_power": 66,
                "perfect_arc": 68,
            },
            {
                "shot_number": 8,
                "name": "Right low lane spot",
                "court_angle": 25,
                "points": 2,
                "perfect_power": 64,
                "perfect_arc": 67,
            },
            {
                "shot_number": 9,
                "name": "Right middle lane spot",
                "court_angle": 40,
                "points": 2,
                "perfect_power": 60,
                "perfect_arc": 65,
            },
            {
                "shot_number": 10,
                "name": "Right high lane spot",
                "court_angle": 55,
                "points": 2,
                "perfect_power": 56,
                "perfect_arc": 63,
            },
            {
                "shot_number": 11,
                "name": "Right upper lane spot",
                "court_angle": 70,
                "points": 2,
                "perfect_power": 52,
                "perfect_arc": 61,
            },
            {
                "shot_number": 12,
                "name": "Free three-point shot",
                "court_angle": "outside 3-point line",
                "points": 3,
                "perfect_power": 115,
                "perfect_arc": 82,
            },
        ]

        self.total_possible_score = 0
        self.total_two_point_shots = 0
        self.total_three_point_shots = 0

        for spot in self.shooting_spots:
            self.total_possible_score += spot["points"]
            if spot["points"] == 2:
                self.total_two_point_shots += 1
            elif spot["points"] == 3:
                self.total_three_point_shots += 1

    def format_court_angle(self, court_angle) -> str:
        if isinstance(court_angle, int):
            return f"{court_angle}°"
        return str(court_angle)

    def get_ranked_players(self):
        return sorted(
            self.players,
            key=lambda player: (player.score, player.shots_made),
            reverse=True,
        )

    def make_unique_name(self, name: str) -> str:
        existing_names = []

        for player in self.players:
            existing_names.append(player.name)

        if name not in existing_names:
            return name

        number = 2
        new_name = name + str(number)

        while new_name in existing_names:
            number += 1
            new_name = name + str(number)

        print(f"Duplicate name detected. Player name changed to {new_name}.")
        return new_name

    def add_player(self, name: str):
        unique_name = self.make_unique_name(name)
        player = Player(
            unique_name,
            self.total_possible_score,
            self.total_two_point_shots,
            self.total_three_point_shots,
        )
        self.players.append(player)

    def get_number_input(self, prompt: str, minimum: int, maximum: int) -> int:
        while True:
            user_input = input(prompt)

            try:
                number = int(user_input)

                if number < minimum or number > maximum:
                    print(f"Please enter a number between {minimum} and {maximum}.")
                else:
                    return number

            except ValueError:
                print("Please enter a valid number.")

    def check_shot(self, spot: dict, power: int, arc: int) -> tuple[bool, str]:
        perfect_power = spot["perfect_power"]
        perfect_arc = spot["perfect_arc"]

        min_power = perfect_power - self.success_margin
        max_power = perfect_power + self.success_margin
        min_arc = perfect_arc - self.success_margin
        max_arc = perfect_arc + self.success_margin

        power_ok = min_power <= power <= max_power
        arc_ok = min_arc <= arc <= max_arc

        if power == perfect_power and arc == perfect_arc:
            return True, "Perfect swish! Perfect power and perfect arc."

        if power_ok and arc_ok:
            return True, "Nice shot! The ball goes in."

        if arc_ok and power < min_power:
            return False, "Good arc, but not enough power. The ball falls short."

        if arc_ok and power > max_power:
            return False, "Good arc, but too much power. The ball hits the back rim."

        if power_ok and arc < min_arc:
            return False, "Good power, but the arc is too flat. The ball hits the front rim."

        if power_ok and arc > max_arc:
            return False, "Good power, but the arc is too high. The shot drops short."

        return False, "Both power and arc are off. Missed shot."

    def play_turn(self, player: Player):
        print()
        print(f"{player.name} starts shooting!")

        for spot in self.shooting_spots:
            print()
            print(f"Shot {spot['shot_number']} of {self.total_shots}")
            print(f"Spot: {spot['name']}")
            print(f"Court angle: {self.format_court_angle(spot['court_angle'])}")
            print(f"Points: {spot['points']}")
            print("Shooting power range: 0-200")
            print("Arc angle range: 0-90")

            if spot["shot_number"] == self.total_shots:
                print("You are outside the three-point line. You may need more power and a higher arc.")

            power = self.get_number_input(
                "Enter shooting power: ",
                self.min_power_input,
                self.max_power_input,
            )

            arc = self.get_number_input(
                "Enter arc angle: ",
                self.min_arc_input,
                self.max_arc_input,
            )

            made, feedback = self.check_shot(spot, power, arc)

            print(feedback)

            if made:
                print(f"You scored {spot['points']} points.")
            else:
                print("You scored 0 points.")

            player.record_shot(
                spot["shot_number"],
                spot["name"],
                spot["court_angle"],
                spot["points"],
                spot["perfect_power"],
                spot["perfect_arc"],
                power,
                arc,
                made,
                feedback,
            )

            print(f"Current score: {player.get_score_display()}")

    def show_final_results(self):
        print()
        print("Game Over!")
        print()
        print("Final Results")

        ranked_players = self.get_ranked_players()

        rank = 1
        for player in ranked_players:
            print(
                f"{rank}. {player.name} - "
                f"{player.get_score_display()} - "
                f"{player.shots_made}/{player.shots_attempted} made"
            )
            rank += 1

        print()
        for player in ranked_players:
            print("-------------------------")
            player.show_summary()

    def save_results(self):
        ranked_players = self.get_ranked_players()

        try:
            with open(self.high_score_file, "a", encoding="utf-8") as file:
                for player in ranked_players:
                    file.write(
                        f"{player.name}, "
                        f"Score: {player.get_score_display()}, "
                        f"Made: {player.shots_made}/{player.shots_attempted}, "
                        f"2PT: {player.made_two_pointers}/{player.total_two_point_shots}, "
                        f"3PT: {player.made_three_pointers}/{player.total_three_point_shots}, "
                        f"Shooting Percentage: {player.get_shooting_percentage():.1f}%\n"
                    )

            print()
            print("Results have been saved to high_scores.txt.")

        except OSError:
            print("The results could not be saved.")

    def play_game(self):
        print("Welcome to Hoop Points Challenge!")
        print()
        print("Rules:")
        print(f"Each player completes {self.total_shots} shots in order.")
        print("The first 11 shots are fixed 2-point spots.")
        print("The 12th shot is a free 3-point shot from outside the three-point line.")
        print("For each shot, enter shooting power and arc angle.")
        print("Shooting power must be between 0 and 200.")
        print("Arc angle must be between 0 and 90.")
        print("A shot is made if both values are within 5 of the perfect values.")
        print()

        number_of_players = self.get_number_input(
            "How many players want to play? ",
            1,
            10,
        )

        for i in range(number_of_players):
            while True:
                name = input(f"Enter player {i + 1} name: ").strip()

                if name == "":
                    print("Please enter a valid name.")
                else:
                    self.add_player(name)
                    break

        for player in self.players:
            self.play_turn(player)

        self.show_final_results()
        self.save_results()


if __name__ == "__main__":
    game = Game()
    game.play_game()
