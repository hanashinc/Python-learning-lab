#RPG character profile
full_dot = '●'
empty_dot = '○'


def create_character(character_name, strength, intelligence, charisma):

    # Validate character name
    if not isinstance(character_name, str):
        return "The character name should be a string"

    if character_name == "":
        return "The character should have a name"

    if len(character_name) > 10:
        return "The character name is too long"

    if " " in character_name:
        return "The character name should not contain spaces"

    # Validate stats
    stats = [strength, intelligence, charisma]

    if not all(isinstance(stat, int) and not isinstance(stat, bool) for stat in stats):
        return "All stats should be integers"

    if any(stat < 1 for stat in stats):
        return "All stats should be no less than 1"

    if any(stat > 4 for stat in stats):
        return "All stats should be no more than 4"

    if sum(stats) != 7:
        return "The character should start with 7 points"

    # Generate character sheet
    return (
        f"{character_name}\n"
        f"STR {'●' * strength}{'○' * (10 - strength)}\n"
        f"INT {'●' * intelligence}{'○' * (10 - intelligence)}\n"
        f"CHA {'●' * charisma}{'○' * (10 - charisma)}"
    )
    
