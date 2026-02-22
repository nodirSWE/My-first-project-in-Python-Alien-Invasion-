class Settings:
    def __init__(self, difficulty="easy"):

        self.screen_width = 1450
        self.screen_height = 850
        self.bg_color = (230, 230, 230)

        # Kema sozlamalari
        self.ship_speed = 1.0
        self.ship_limit = 3

        # alien sozlamalari
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        # O'q sozlamalari
        self.bullet_speed = 1.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 100
        self.speedup_scale = 1.1
        self.score_scale = 1.5
        self.initialize_dynamic_settings()
        self.set_difficulty(difficulty)

    def set_difficulty(self, difficulty):
        if difficulty == "easy":
            self.alien_speed = 1.0

        elif difficulty == "medium":
            self.alien_speed = 3.0

        elif difficulty == "hard":
            self.alien_speed = 5.0

    def initialize_dynamic_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0
        self.alien_points = 50

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        print(self.alien_points)
