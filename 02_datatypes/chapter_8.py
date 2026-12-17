#mutables
#basics of lists 

ingredients = ["water","milk","black tea"]
ingredients.append("sugar")

print(f"Ingredients are : {ingredients}")

ingredients.remove("water")

print(f"Ingredients are : {ingredients}")
spice_options = ["ginger","cardamom"]
chai_ingredients =["water","milk"]

chai_ingredients.extend(spice_options)

print(f"Chai : {chai_ingredients}")

chai_ingredients.insert(2,"black tea")

print(f"Chai : {chai_ingredients}")

last_added = chai_ingredients.pop()
print(f"{last_added} was removed from chai ingredients")
print(f"Chai : {chai_ingredients}")
chai_ingredients.reverse()
print(f"reverse:{chai_ingredients}")
chai_ingredients.sort()
print(f"sorted:{chai_ingredients}")

sugar_levels = [1,2,3,4,5]
print(f"Maximum sugar level :{max(sugar_levels)}")
print(f"Minimum sugar level :{min(sugar_levels)}")

base_liquid = ["water","milk"]
extra_flavor = ["ginger","cardamom"]

full_liquid_mix = base_liquid + extra_flavor
print(f"Full liquid mix :{full_liquid_mix}")

strong_brew = ["black tea"] * 3
print(f"Strong brew :{strong_brew}")

raw_spices = bytearray(b"CINNAMON")
print(f"Raw spices :{raw_spices}")