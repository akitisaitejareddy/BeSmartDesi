def calculate_profit(cost, selling, fees):
    
    profit = selling - cost - fees

    return profit



def calculate_margin(cost, selling, fees):

    if selling == 0:
        return 0

    profit = calculate_profit(
        cost,
        selling,
        fees
    )

    margin = (profit / selling) * 100

    return round(margin,2)



def calculate_opportunity_score(
        profit,
        margin,
        selling_price):


    score = 0


    # Margin score

    if margin >= 60:
        score += 50

    elif margin >= 40:
        score += 40

    elif margin >= 20:
        score += 25

    else:
        score += 10



    # Profit score

    if profit >= 20:
        score += 30

    elif profit >= 10:
        score += 20

    else:
        score += 10



    # Price score

    if selling_price >= 20 and selling_price <=100:
        score +=20

    elif selling_price <20:
        score +=10

    else:
        score +=15


    return score

def get_recommendation(score):
    
    if score >= 90:
        return "🔥 Strong Product Candidate"

    elif score >= 75:
        return "👍 Good Product - Research More"

    elif score >= 60:
        return "⚠️ Medium Opportunity"

    else:
        return "❌ High Risk Product"