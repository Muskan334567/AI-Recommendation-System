import tkinter as tk
from tkinter import messagebox

# Movie Database
movies = {
    "Avengers": ["Action", "Sci-Fi"],
    "Interstellar": ["Sci-Fi", "Adventure"],
    "John Wick": ["Action", "Thriller"],
    "Titanic": ["Romance", "Drama"],
    "The Hangover": ["Comedy"],
    "Guardians of the Galaxy": ["Action", "Sci-Fi", "Comedy"]
}

def recommend_movies():
    selected_genres = []

    for genre, var in genre_vars.items():
        if var.get():
            selected_genres.append(genre)

    if not selected_genres:
        messagebox.showwarning(
            "Warning",
            "Please select at least one genre."
        )
        return

    results = []

    for movie, genres in movies.items():
        score = len(set(selected_genres) & set(genres))

        if score > 0:
            results.append((movie, score))

    results.sort(key=lambda x: x[1], reverse=True)

    output.delete("1.0", tk.END)

    if results:
        output.insert(tk.END, "Recommended Movies:\n\n")

        for movie, score in results:
            output.insert(
                tk.END,
                f"{movie}  |  Match Score: {score}\n"
            )
    else:
        output.insert(
            tk.END,
            "No recommendations found."
        )

# Main Window
root = tk.Tk()
root.title("Smart Movie Recommendation System")
root.geometry("600x500")

title = tk.Label(
    root,
    text="Smart Movie Recommendation System",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

tk.Label(
    root,
    text="Select Your Favorite Genres",
    font=("Arial", 12)
).pack()

genres = [
    "Action",
    "Sci-Fi",
    "Adventure",
    "Comedy",
    "Romance",
    "Thriller"
]

genre_vars = {}

for genre in genres:
    var = tk.BooleanVar()
    genre_vars[genre] = var

    cb = tk.Checkbutton(
        root,
        text=genre,
        variable=var,
        font=("Arial", 11)
    )
    cb.pack(anchor="w", padx=50)

btn = tk.Button(
    root,
    text="Get Recommendations",
    font=("Arial", 12, "bold"),
    command=recommend_movies
)
btn.pack(pady=15)

output = tk.Text(
    root,
    height=12,
    width=60
)
output.pack(pady=10)

root.mainloop()