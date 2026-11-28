masala_spices=("cumin", "coriander", "turmeric")

(spices1, spices2, spices3) = masala_spices

print(f"Min masala spices:{spices1}, {spices2}, {spices3}")

ginger_ration,cadramom_ration=2,1

print(f"Ratio is :{ginger_ration}:{cadramom_ration}")

ginger_ration,cadramom_ration=cadramom_ration,ginger_ration
print(f"Swapped ratio is :{ginger_ration}:{cadramom_ration}")

#membership

print(f"Is Turmeric in masala spices? {'Turmeric' in masala_spices}")

