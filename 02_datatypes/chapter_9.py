essential_spices = {"ginger","cardamom","cinnamon"}
optional_spices = {"cloves","nutmeg","ginger"}

all_spices = essential_spices | optional_spices
print(f"All spices :{all_spices}")

comm = essential_spices & optional_spices
print(f"comm : {comm}")

only_in_ess = essential_spices - optional_spices
print(f"only in ess spices:{only_in_ess}")

print(f"is 'cloves' in essential spices? {'cloves'in essential_spices }")


