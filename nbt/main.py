from nbt import nbt

nbtfile = nbt.NBTFile("level.dat", "rb")

print(nbtfile["Data"]["WorldGenSettings"]["seed"])
