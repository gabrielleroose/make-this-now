# Copyright © 2023-2025, Indiana University
# BSD 3-Clause License

from flask import Flask, render_template, url_for, redirect, request
from flaskapp import database as db


app = Flask(__name__)


# all routes are below this code
            
@app.route("/")
def display_index():
    all_recipes=db.get_recipes()
    return render_template("index.html", all_recipes=all_recipes)


@app.route("/about/")
def display_about():
    return render_template("about.html")

@app.route("/recipe/<recipe_id>/")
def display_recipe(recipe_id):
    specific_recipe = db.get_one_recipe(recipe_id)
    specific_recipe["rating"] = "⭐" * int(specific_recipe["rating"])
    return render_template("recipe.html", recipe=specific_recipe)



# ####################          RECIPE-FORM          ############################ #


def sluggify_recipe_name(name: str) -> str:
    """Convert a recipe name to a "slug" string

    Recipe names typically have spaces, which look like %20 in a URL. This looks terrible, so we will replace the spaces with a hyphen: `-`.

    >>> sluggify_recipe_name("Three Bean Chili")
    'Three-Bean-Chili'
    >>> sluggify_recipe_name("S'mores")
    'Smores'
    """
    return name.replace(" ", "-").replace("'", "")


@app.route("/add-recipe/", methods=["GET", "POST"])
def handle_new_recipe():
    if request.method == "GET":
        return render_template("recipe-form.html")

    # POST
    # if POST method - we are grabbing the form data
    else:
        # Variab;es where the value is the form data

        # What if the user types in a name that is 60 chars long?
        name = request.form["name"]
        assert 1 <= len(name) <= 50

        slug = sluggify_recipe_name(name)
        description = request.form["description"]
        assert 1 <= len(description) <= 800

        rating = request.form["rating"]
        assert rating in ("1", "2", "3", "4", "5")

        url = request.form["url"]
        assert 1 <= len(url) <= 255
        image = "images/recipe-images/null_image.jpg"


        db.add_recipe(
            {
                "name": name,
                "slug": slug,
                "description": description,
                "rating": rating,
                "url": url,
                "image": image,
            }
        )

        return redirect(url_for("display_index"))


# Route to handle recipe deletion
@app.route("/recipe/<rid>/delete/", methods=["POST"])
def handle_delete_recipe(rid):
    db.delete_recipe(rid)
    # when done deleting the recipe
    # redirect our app to run the "show the homepage" index route
    return redirect(url_for("display_index"))


@app.route("/recipe/<rid>/update/rating/", methods=["POST"])
def handle_rating_update(rid):
    # gets new rating from the form
    new_rating = request.form['rating']
    # use db to update the rating value
    db.update_rating(rid, new_rating)
    # return / redirect the use to the home page
    return redirect(url_for("display_index"))


