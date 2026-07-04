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
        if all(item in user_ingredients for item in recipe['ingredients']):
            matched.append(recipe)

    return render_template('result.html', recipes=matched, user_ingredients=user_ingredients)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
