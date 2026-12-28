import re

shopping_list = "Apple  :::::3:Orange  |  2|||Lemon --1 AND Date :: 10"
pattern = r"\s*(?:[:|\-]+|AND)\s*"

print(re.split(pattern, shopping_list))
