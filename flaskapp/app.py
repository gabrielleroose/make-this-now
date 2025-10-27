# Copyright © 2023-2025, Indiana University
# BSD 3-Clause License

from flask import Flask, render_template, url_for, redirect, request
import csv

app = Flask(__name__)

def load_recipes() -> dict[str, dict[str, str]]:
    with open("recipes.csv", "r") as csvf:
        recipes = {}
        for row in csv.DictReader(csvf):
            recipes[row["slug"]] = row
    return recipes

# all routes are below this code



@app.route("/")
def display_index():
    # all_recipes = load_recipes()
    return render_template("index.html", all_recipes=load_recipes())


@app.route("/about/")
def display_about():
    return render_template("about.html")

@app.route("/recipes/<recipe_id>")
def display_recipe(recipe_id):
    all_recipes=load_recipes()
    recipe = all_recipes[recipe_id]
    recipe['rating'] = "⭐️" * int(recipe['rating'])
    return render_template("recipe.html", recipe=recipe)


@app.route("/add-recipe/", methods=['GET', 'POST'])
def handle_new_recipe():
    # if GET method - see the add recipe form
    if request.method == 'GET':
        return render_template("recipe-form.html")

    # if POST method - we are grabbing the form data
    else:
        return redirect(url_for('display_index'))