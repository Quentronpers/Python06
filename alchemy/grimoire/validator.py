# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  validator.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 13:55:34 by qdecross        #+#    #+#               #
#  Updated: 2026/02/09 14:55:33 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def validate_ingredients(ingredients: str) -> str:
    elements = ["fire", "water", "earth", "air"]
    if any(elem in ingredients for elem in elements):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
