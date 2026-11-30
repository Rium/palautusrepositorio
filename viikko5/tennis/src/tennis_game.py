class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1

    def score_translator(self, score):
        if score == 0:
            return "Love"
        elif score == 1:
            return "Fifteen"
        elif score == 2:
            return "Thirty"
        elif score == 3:
            return "Forty"

    def even_score(self):
        if self.player1_score < 3:
            return f"{self.score_translator(self.player1_score)}-All"
        else:
            return "Deuce"

    def win_checker(self):
        if self.player1_score > self.player2_score:
            lead = self.player1_name
        else:
            lead = self.player2_name

        if abs(self.player1_score - self.player2_score) == 1:
            return f"Advantage {lead}"
        else:
            return f"Win for {lead}"

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self.even_score()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            return self.win_checker()        
        else:
            return f"{self.score_translator(self.player1_score)}-{self.score_translator(self.player2_score)}"
