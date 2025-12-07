class Movies:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

class Comedy(Movies): # Наследует всё от Movies
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Комедии: {self.movies}'   
    
class Drama(Movies):  # Наследует всё от Movies
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Драмы: {self.movies}'     
# СОЗДАЁМ ОБЪЕКТЫ    
comedy = Comedy() 
drama = Drama()

# ДОБАВЛЯЕМ ФИЛЬМЫ И ВЫВОДИМ РЕЗУЛЬТАТЫ
result = comedy.add_movie('Большой куш')
print(result)

result = drama.add_movie('Оружейный барон')
print(result)

