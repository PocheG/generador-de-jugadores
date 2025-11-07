import random

posible_categories=["Principiante","Intermedio","Avanzando", "Experto"]
min_elo= 100
max_elo=2000
min_age=18
mid_age=34
max_age=50
posible_gender=["M","F"]
min_coords=-100
max_coords=100
min_time_slots=8
max_time_slots=21
class PlayersGenerator:

  def generate_players(self):
    players=[]

    for number in range(2,100):
      player={
          "category": random.choice(posible_categories),
          "elo": random.randint(min_elo, max_elo),
          "age_range": [
              random.randint(min_age, mid_age),
              random.randint(mid_age, max_age)
          ],
          "gender_preference": random.choice(posible_gender),
          "location": {
              "lat": round(random.uniform(min_coords, max_coords), 4),
              "lon": round(random.uniform(min_coords, max_coords), 4)
          },
          "time_slots": sorted([
              random.randint(min_time_slots, max_time_slots),
              random.randint(min_time_slots, max_time_slots)
          ]),
          "required_slots": random.randint(1, 3)
      }
      players.append(player)
    return players
