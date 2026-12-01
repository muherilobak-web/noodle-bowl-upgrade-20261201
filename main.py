# Miso-Butter Ramen: one pack of instant noodles, upgraded into a rich, layered bowl.
import os

# Design: TEXT is built as one self-contained recipe in six blocks —
# boost (flavour base), protein + veg + egg (toppings), numbered steps
# (cook order), variations, and tips — so the bowl reads top-down
# from pantry additions to plating. Keep TEXT verbatim when editing.
TEXT = """Miso-Butter Ramen
One pack instant noodles, upgraded.

Broth boost: 1 tbsp miso, 15 g butter, 1 tsp soy sauce, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp rice vinegar, 1/2 tsp sugar, 1 garlic clove, 1 tsp ginger.
Also: 100 g chicken thigh, 60 g mushrooms, 30 g spinach, 1 spring onion, 1 egg, sesame seeds, 1 nori sheet, extra chilli.

1. Boil 500 ml water on high; boil the egg separately 6.5 min, cool and halve.
2. Cook chicken on medium 6 min; slice.
3. Cook noodles 2 min, add mushrooms and spinach for 1 min.
4. Heat off: stir in the boost until the butter melts.
5. Bowl up noodles, chicken, egg, mushrooms.
6. Top with spring onion, sesame, nori, chilli. Serve at once.

Variations: (1) Spicy peanut: butter -> 1 tbsp peanut butter + 1 tsp chilli. (2) Veggie tofu: chicken -> 100 g fried tofu.
Tips: (1) Boost goes in off heat, so garlic and chilli never burn. (2) Simmer gently, never hard-boil, so broth stays clear, noodles springy. (3) Eat right after assembling."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
