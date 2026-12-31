def prix_course(prix, heure):
    if heure >= 20 or heure < 6:
      return prix * 1.5
    else:
       return prix

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15
