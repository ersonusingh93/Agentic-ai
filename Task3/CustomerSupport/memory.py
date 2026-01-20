last_interaction = {}

def save_interaction(user_query, response):
    last_interaction["query"] = user_query
    last_interaction["response"] = response

def get_last_interaction():
    return last_interaction
