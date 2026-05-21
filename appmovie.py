from movie import Movie


movie_unknown = Movie("L'Inconnue", 2026, 139)
print(type(movie_unknown))
print(movie_unknown)
print(movie_unknown.title)
print(f"{movie_unknown.title} ({movie_unknown.year})")

movie_querido = Movie("El ser querido", 2026)
print(movie_querido)

movie_hope = Movie(title="Hopeu", year=2026, duration=160)

movie_coward = Movie("Coward", 2026, duration=120)

selection_cannes = [movie_unknown, movie_hope, movie_querido, movie_coward]


print()
print("Sélection Festival de Cannes")
for movie in selection_cannes:
    duration_info = f" ({movie.duration} mn)" if movie.duration is not None else ''
    print(f"- {movie.year} - {movie.title}{duration_info}")

print()
print("Sélection Festival de Cannes (2)")
for movie in selection_cannes:
    print(
        f"- {
            movie.year
        } - {
            movie.title
        }{
            f" ({movie.duration} mn)" if movie.duration is not None else ''
        }"
    )

movie_coward.synopsis = "Pierre, jeune soldat belge, veut faire ses preuves au combat durant la Première Guerre mondiale. Derrière les lignes, il rencontre Francis, chargé de trouver une façon de remonter le moral."
print(movie_coward) # str
print(str(movie_coward))
print(repr(movie_coward))
