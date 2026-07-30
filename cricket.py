class CricketStats:
    def __init__(self):
       
        self.players = [
            {"name": "Virat", "runs": 120, "balls": 75, "wickets": 0},
            {"name": "Hardik", "runs": 45, "balls": 25, "wickets": 3},
            {"name": "Sky", "runs": 95, "balls": 50, "wickets": 0},
            {"name": "Bumrah", "runs": 10, "balls": 15, "wickets": 4},
        ]

    def process_statistics(self):
        high_strike_rate_players = []

        for p in self.players:
           
            p["strike_rate"] = (p["runs"] / p["balls"] * 100) if p["balls"] > 0 else 0
            
            if p["strike_rate"] > 150:
                high_strike_rate_players.append(p)

      
        orange_cap = max(self.players, key=lambda x: x["runs"])
        
      
        purple_cap = max(self.players, key=lambda x: x["wickets"])

        
        ranked_players = sorted(self.players, key=lambda x: x["runs"], reverse=True)

       
        print("--- Cricket Performance Dashboard ---")
        print(f"Orange Cap Winner: {orange_cap['name']} ({orange_cap['runs']} runs)")
        print(f"Purple Cap Winner: {purple_cap['name']} ({purple_cap['wickets']} wickets)")
        
        print("\nPlayers with Strike Rate > 150:")
        for p in high_strike_rate_players:
            print(f"- {p['name']} (SR: {p['strike_rate']:.2f})")

        print("\nPlayer Rankings by Runs:")
        for rank, p in enumerate(ranked_players, start=1):
            print(f"{rank}. {p['name']} - {p['runs']} runs")

if __name__ == "__main__":
    cricket = CricketStats()
    cricket.process_statistics()
