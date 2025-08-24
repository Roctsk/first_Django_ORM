import django_setup
from my_project.models import Genre, Game 

#rpg = Genre.objects.create(name="RPG")
#fps = Genre.objects.create(name="FPS")
#strategy = Genre.objects.create(name="Strategy")

#game1 = Game.objects.create(title="The Witcher 3", relise_year=2015, rating=9.5)
#game1.genres.add(rpg)      

#game2 = Game.objects.create(title="CS:GO", relise_year=2012, rating=8.8)
#game2.genres.add(fps)

#game3 = Game.objects.create(title="Civilization VI", relise_year=2016, rating=9.0)
#game3.genres.add(strategy)

#games = Game.objects.all()
#for g in games:
 #   print(g.title, g.relise_year, g.rating)

#canre = Game.objects.get(title="CS:GO")
#print(canre.rating)

# canre = Game.objects.get(title="CS:GO")
# canre.rating = 8.9
# canre.save()
