# TrackStar

A desktop app for a high school track and field team, built for my track coach as the client. Athletes use it to follow workouts, record personal bests and save recipes. Coaches use it to look up team results and plan around meets.

I designed and built it in Python with Tkinter for my Grade 12 computer science final project in May 2024.

![TrackStar home screen](screenshots/home.png)

## Features

### Workouts that adjust before a meet
Athletes go through a circuit one exercise at a time. If a meet is less than a week away, the app lowers the sets and reps for athletes synced with the team. Here, 3x15 goblet squats became 2x12 because a meet was four days away.

![Workout screen showing a reduced set of goblet squats](screenshots/workout.png)

### Team results
Coaches can search by name, filter by level and event, and see the top three athletes in an event. The ranking knows that lower is better for running and higher is better for jumps and throws. When a synced athlete records a new personal best in one of their events, the team results update too.

![Top three long jump results](screenshots/team-data.png)

### Meet calendar
Coaches can add and delete meets and see how many days are left until each one.

![Meet calendar counting down to the next meet](screenshots/calendar.png)

### Recipes
Athletes can browse example recipes and save up to 10 of their own.

![Recipe screen](screenshots/recipes.png)

### Accounts
Each athlete has their own login, personal bests and recipes.

![Login screen](screenshots/login.png)

## Run it

You need Python 3 with Tkinter, which is included in the installers from [python.org](https://www.python.org/downloads/). There's nothing else to install.

```sh
git clone https://github.com/victorialu0515/trackstar.git
cd trackstar
python3 trackstar.py
```

| To open | Use |
|---|---|
| The app | Username `demo`, password `demo` |
| Team Data | Password `track` |

To see a workout adjust, choose **Yes** when asked to sync your data. Then open **Team Data**, click **meet calendar**, and choose **Edit > Add Meet** to add a meet within the next six days. Go back to **Home** and start a workout.

The app was designed on a Mac. It may look different without the custom fonts I used, which aren't included here.

## How it's built

- **Screens:** each screen is a class that inherits from a shared `Screen` class, which handles the window, menu and navigation.
- **Data:** accounts, results, meets, workouts and recipes are stored in text files, so everything is kept between sessions.

This is a school project, and passwords are stored as plain text. **Don't sign up with a password you use anywhere else.** If I built it again, I'd hash the passwords and use a database.
