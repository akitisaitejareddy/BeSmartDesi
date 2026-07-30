def calculate_profit_margin(cost, selling_price):
    
    profit = selling_price - cost

    margin = (profit / selling_price) * 100

    return round(margin,2)



def calculate_roi(cost, selling_price):

    profit = selling_price - cost

    roi = (profit / cost) * 100

    return round(roi,2)



def product_score(cost, selling_price):

    margin = calculate_profit_margin(
        cost,
        selling_price
    )

    roi = calculate_roi(
        cost,
        selling_price
    )


    score = 0


    if margin >= 40:
        score += 50

    elif margin >= 20:
        score += 30

    else:
        score += 10



    if roi >= 100:
        score += 50

    elif roi >= 50:
        score += 30

    else:
        score += 10


    return score



def recommendation(score):

    if score >= 80:

        return "Excellent Product"

    elif score >= 60:

        return "Good Product"

    elif score >= 40:

        return "Needs Research"

    else:

        return "Avoid"