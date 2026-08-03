from youtubesearchpython import VideosSearch
import json
import time

RECIPES_FILE = 'recipes.json'

with open(RECIPES_FILE, encoding='utf-8') as f:
    recipes = json.load(f)

updated = 0
for recipe in recipes:
    if recipe.get('youtube_id'):
        continue
    query = f"{recipe.get('name','')} recipe"
    try:
        vs = VideosSearch(query, limit=1)
        result = vs.result()
        items = result.get('result', [])
        if items:
            vid = items[0].get('id')
            title = items[0].get('title')
            recipe['youtube_id'] = vid
            recipe['youtube_title'] = title
            updated += 1
        time.sleep(0.5)
    except Exception as e:
        print(f"Error searching {query}: {e}")

with open(RECIPES_FILE, 'w', encoding='utf-8') as f:
    json.dump(recipes, f, ensure_ascii=False, indent=2)

print(f"Updated {updated} recipes with YouTube IDs.")
