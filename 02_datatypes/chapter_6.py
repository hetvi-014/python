chai_type = "Ginger chai"
customer_name = "Priya"

print(f"order for {customer_name}: {chai_type}")

chai_desc = "Aromatic and bold more"
#indexing A=0,r=1
print(f"first word :{chai_desc[0:8]}")
print(f"last word :{chai_desc[12:]}")
print(f"last word :{chai_desc[::-1]}")

lable_text = "chai SpE`cial"
encoded = lable_text.encode("utf-8")
print(f"non encoded: {lable_text}")

print(f"encoded: {encoded}")
decode_lable = encoded.decode("utf-8")
print(f"dencoded label : {decode_lable}")
