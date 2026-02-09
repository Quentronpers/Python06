# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  spellbook.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 13:55:22 by qdecross        #+#    #+#               #
#  Updated: 2026/02/09 14:55:05 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients
    if "INVALID" in validate_ingredients(ingredients):
        return (f"Spell rejected: {spell_name}"
                f"({validate_ingredients(ingredients)})")
    else:
        return (f"Spell recorded: {spell_name}"
                f"({validate_ingredients(ingredients)})")
