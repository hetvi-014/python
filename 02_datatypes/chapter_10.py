chai_order = dict(type="Masala Chai", size="Large",sugar=2)
print(f"Chai order:{chai_order}")

chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"Recipe base:{chai_recipe['base']}")
print(f"Recipe after deletion:{chai_recipe}")

del chai_recipe["liquid"]
print(f"Recipe after deletion:{chai_recipe}")

print(f"Is sugar in the order?{'sugar' in chai_order}")
chai_order = {"type":"ginger chai","size":"medium","sugar":1}


