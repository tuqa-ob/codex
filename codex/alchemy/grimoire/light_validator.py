from .light_spellbook import light_spell_allowed_ingredients

def validate_ingredients(ingredients: str) -> str:
    allowed: list[str] = light_spell_allowed_ingredients()
    valid: bool = False

    for i in ingredients.split():
        if i.lower() in allowed:
            valid = True
            break
    if valid:
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
