#RPG character profile
full_dot = '●'
empty_dot = '○'

def create_character(name,strength,intelligence,charism):
    if not isinstance(name, str):
        return "The character name should be a string."
    elif name == "":
        return "The character should have a name."
    elif len(name) >= 10 :
        return "The character name is too long."
    elif " " in name:
        return "The character name should not contain spaces"
    
