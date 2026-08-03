from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load recipes from JSON file
with open('recipes.json', encoding='utf-8') as f:
    recipes = json.load(f)

# Home page route
@app.route('/')
def index():
    return render_template('index.html')

# Recipe matching route
@app.route('/get_recipe', methods=['GET'])
def get_recipe():
    user_input = request.args.get('ingredients', '').lower().split(',')
    user_ingredients = [i.strip() for i in user_input]
    matched = []

    for recipe in recipes:
        # count how many ingredients from the recipe appear in user input
        recipe_ings = [ing.lower() for ing in recipe.get('ingredients', [])]
        match_count = sum(1 for ing in recipe_ings if ing in user_ingredients)
        if match_count > 0:
            # include match metadata to allow sorting and display
            r = dict(recipe)
            r['_match_count'] = match_count
            r['_total_ings'] = len(recipe_ings)
            matched.append(r)

    # sort by most matched ingredients, then by fewest total ingredients (more likely doable)
    matched.sort(key=lambda r: (-r['_match_count'], r['_total_ings'], r.get('name','')))

    return render_template('result.html', recipes=matched, user_ingredients=user_ingredients)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
