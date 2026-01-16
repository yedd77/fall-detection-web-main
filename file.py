import os

folder = "C:/Users/hamid/Downloads/Fall_Detection/test/labels"
existing_names = set()


for filename in os.listdir(folder):
    if not filename.endswith(".txt"):
        continue

    # Remove the _txt.rf.<hash> part
    name_parts = filename.split("_png.rf.")
    if len(name_parts) != 2:
        continue  # Skip if doesn't match pattern

    base_name = name_parts[0] + ".txt"
    new_name = base_name
    count = 1

    # Avoid filename conflict
    while new_name in existing_names or os.path.exists(os.path.join(folder, new_name)):
        new_name = f"{name_parts[0]}_{count}.txt"
        count += 1

    # Rename the file
    old_path = os.path.join(folder, filename)
    new_path = os.path.join(folder, new_name)
    os.rename(old_path, new_path)
    existing_names.add(new_name)
    print(f"Renamed: {filename} → {new_name}")
