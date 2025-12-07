class PointsForPlace:
    @staticmethod
    def get_points_for_place(place):
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
            return 0
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
            return 0
        else:
            return 101 - place  # ← не используем self — можно сделать статическим!

class PointsForMeters:
    @staticmethod
    def get_points_for_meters(meters):
        if meters < 0:
            print("Количество метров не может быть отрицательным")
            return 0
        else:
            return meters * 0.5  # ← не используем self — можно сделать статическим!

class TotalPoints(PointsForPlace, PointsForMeters):
    @staticmethod
    def get_total_points(meters, place):
        points_place = PointsForPlace.get_points_for_place(place)
        points_meters = PointsForMeters.get_points_for_meters(meters)
        total = points_place + points_meters
        return total

# --- ТЕСТЫ ---

points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10)) 

