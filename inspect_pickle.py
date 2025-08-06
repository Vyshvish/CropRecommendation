import pickle

with open("C:\\Users\\gv586\\SmartAgriculture\\src\\crop_model.pkl", "rb") as f:
    data = pickle.load(f)

print(type(data))
print(data)