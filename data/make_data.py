"""Writes 200 made-up reviews and 40 questions for Pocketwave, a podcast app that does not exist."""
import json
import random
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

FOLDER = Path(__file__).parent

RELEASES = {
    "4.0": date(2026, 1, 12),
    "4.1": date(2026, 3, 9),
    "4.2": date(2026, 5, 4),
    "4.3": date(2026, 7, 6),
}
DAYS_PER_RELEASE = 54

# One topic per review, so every count has one right answer.
REVIEWS = {
    "sound_delay": """
Sound is late since the update. Worked fine before.
Audio lag on Bluetooth, about a second behind.
There is a delay between pressing play and hearing anything.
The voice comes in way after I hit the button.
Everything is out of sync on my wireless headphones.
Lips move, then the words arrive. Video podcasts are unwatchable.
Audio lags in my Mazda CX-5 but the radio is fine.
My Galaxy Buds play everything a beat behind the picture.
Terrible latency over Bluetooth. Wired is ok.
I press pause and it keeps talking for two more seconds.
El sonido llega tarde desde la actualización.
Der Ton kommt verzögert, seit dem Update.
Playback trails behind the video. Please fix.
Skipping back takes ages before I hear the voice again.
Why is there a gap before the audio starts now?
It used to respond instantly. Now the sound drags behind.
Noticeable audio delay with every pair of earbuds I own.
Speech and picture do not line up any more.
Half a second of lag on every tap. Drives me mad.
The sound catches up only after I restart the phone.
Late audio again. How did this pass testing?
Laggy sound on my kitchen speaker, perfect in other apps.
The host laughs before I see them smile, or the other way round. Out of sync.
Le son est en retard sur la vidéo.
Bluetooth delay makes interviews painful to follow.
Hearing everything slightly after it happens on screen.
""",
    "battery": """
Eats my battery alive.
My Pixel 8 went from 80 to 20 percent overnight with the app closed.
Phone gets hot and dies by lunch.
Battery drain is awful in the background.
I have to charge twice a day now.
Uses more power than my maps and camera together.
Why does a podcast player need this much power?
Consume muchísima batería.
Top of my battery usage list even on days I do not listen.
Runs in the background all night and empties the phone.
Had to uninstall, it was killing my charge.
Great player, but my phone is flat by the evening.
Keeps the phone awake. Warm in my pocket all day.
Der Akku ist nach drei Stunden leer.
Power hungry since the last version.
I force stop it every night or I wake up to a dead phone.
One hour of listening costs me a third of my charge.
Please fix the drain, I carry a power bank just for this.
""",
    "downloads": """
Downloads never finish.
My episode has been stuck at 99% for two days.
Saved episodes vanish when I go offline.
Cannot save anything for my flight.
Offline mode is useless, every file fails.
Queue ten episodes, get three.
It says downloaded, then asks for internet to play it.
Las descargas fallan siempre.
Episodes download again and again and fill my storage.
The download button does nothing.
Got on the subway and none of my saved shows would open.
Failed, retry, failed, retry. Every single episode.
Downloads pause whenever the screen turns off.
Lost my whole offline library this morning.
Only works on wifi even though I allowed mobile data for saving episodes.
Moving episodes to the SD card breaks them.
Files get saved but have zero length.
Downloads are slower than streaming the episode twice.
Auto download picks the wrong shows and skips the new ones.
Heruntergeladene Folgen lassen sich nicht öffnen.
""",
    "ads": """
Too many ads.
Five ads in a row before a ten minute episode.
Full screen ad every time I open the app.
An advert started playing in the middle of a sentence.
The ads are louder than the show.
I closed an ad and another one opened.
Demasiados anuncios.
Banner covers the pause control.
Ads for gambling, really? My kids use this tablet.
More commercials than podcast.
Used to be clean, now it is a billboard.
Cannot skip the video ads.
The close cross on the ads is tiny, I always hit the ad instead.
Zu viel Werbung.
Fake download buttons in the ads.
An ad woke up my baby at full volume.
I understand you need money, but an ad per tap is too much.
Pop up ads while I am driving are dangerous.
Same shoe commercial forty times today.
Ad breaks cut off the end of every episode.
I would stay if there were half as many ads.
Trop de pubs.
""",
    "login": """
Cannot sign in.
Login fails with error E-417 every time.
It logs me out every day.
Password reset email never arrives.
Stuck on the sign in screen.
Says my account does not exist. I made it last year.
The Google sign in button just spins.
No puedo iniciar sesión.
Had to create a second account to get in.
Verification code expires before it reaches me.
Signed out after the update and now it refuses my password.
Why do I have to log in every time I open it?
Login loop: enter password, back to the start.
Ich kann mich nicht mehr anmelden.
""",
    "crash": """
Crashes on start.
Closes itself whenever I tap the share button.
Keeps stopping in the middle of an episode.
Opens, white screen, gone.
Force closes ten times a day.
Se cierra sola todo el tiempo.
It freezes and then quits when I search.
Cannot get past the splash screen before it shuts down.
Crashed and I lost my place in a three hour episode.
App has stopped. App has stopped. App has stopped.
Turning the phone sideways kills the app.
Dies as soon as a call comes in.
Unusable, it shuts down after a minute.
Stürzt ständig ab.
Quits every time I open my playlist.
Crash after crash since I changed phones.
Reinstalled twice and it still closes by itself.
Typing in the search box makes it disappear to the home screen.
""",
    "sleep_timer": """
Please add a sleep timer.
I need it to stop after 45 minutes when I fall asleep.
Would be perfect with a timer for bedtime.
No way to make it switch off at the end of the episode at night?
Every other player has a sleep timer. Why not this one?
I wake up six episodes later. A bedtime timer please.
Falta un temporizador para dormir.
Give us a sleep timer and I will give the last star.
I listen in bed, so auto stop would help a lot.
Missing a sleep function.
Bitte einen Sleep Timer einbauen.
Good app, but it plays all night. Let me set when it stops.
""",
    "android_auto": """
Please support Android Auto.
I am a truck driver and need this on the dashboard screen.
Does not show up in my car display.
Would love to control it from the car screen.
No Android Auto, no fifth star.
Every podcast app I tried works in Android Auto except this one.
Falta compatibilidad con Android Auto.
I have to pick up the phone in traffic because there is no car mode.
Android Auto support would make this my only player.
Please bring it to the car, big buttons and all.
Waiting for Android Auto since I installed it.
Bitte Android Auto unterstützen.
""",
    "price": """
Premium is too expensive.
The yearly plan jumped to $39.99, no thanks.
Another subscription. Let me pay once.
Not worth the money for a podcast player.
Price went up and nothing got better.
Demasiado caro.
I would buy it for a one time price, never monthly.
Premium costs more than my music service.
Cheaper plan for students please.
Viel zu teuer.
""",
    "praise": """
Love it.
Best podcast app I have used.
Simple, clean and fast.
Works perfectly with TalkBack. As a blind listener, thank you.
The speed control helps me learn Portuguese.
Does exactly what it says.
Me encanta.
My morning walk is better with this.
Beautiful design.
Easy enough for my grandmother.
Finds every show I search for.
Five stars, keep going.
Great app, thank you.
Super App.
Switched from another player and I am staying.
The playlists are brilliant.
I like how it remembers where I stopped.
Search is quick and accurate.
Exactly what I wanted.
Très bonne application.
Smooth and reliable.
Lovely colours and easy to read text.
Discovered three new favourite shows this week.
The best part of my commute.
Muy buena.
Nice work.
It just works.
Clear layout, no clutter.
I recommend it to everyone.
Perfect for long runs.
Chapters are a joy to use.
Good app.
The voice boost is excellent for quiet hosts.
Happy with it.
Wunderbar.
Better than the famous ones.
I use it every day.
Skipping silence saves me hours.
Small team, great product.
Really well made.
Excelente.
Queue management is so easy.
Finally a player that respects my time.
Impressive.
My whole family listens with it.
Top.
Everything I need in one place.
Wonderful for history shows.
""",
}

VERSIONS = {
    "sound_delay": ["4.1"] * 19 + ["4.2"] * 5 + ["4.3"] * 2,
    "battery": ["4.2"] * 11 + ["4.3"] * 7,
}
STARS = {
    "sleep_timer": [4, 3, 4],
    "android_auto": [4, 3, 4],
    "praise": [5, 5, 4, 5],
}
COMPLAINT_STARS = [1, 2, 1, 3]

# question, accepted answers, words that identify the one review holding the answer
LOOKUPS = [
    ("Which car model did a user say the audio lags in?", ["CX-5"], "Mazda CX-5"),
    ("Which phone lost most of its battery overnight with the app closed?", ["Pixel 8"], "Pixel 8"),
    ("Which earbuds did a user name when complaining that audio is behind the picture?", ["Galaxy Buds"], "Galaxy Buds"),
    ("At what percentage did one user's episode download get stuck?", ["99"], "99%"),
    ("Which error code does a user see when login fails?", ["E-417", "E417"], "E-417"),
    ("How many ads in a row did a user get before a ten minute episode?", ["five", "5"], "Five ads in a row"),
    ("Which button makes the app close itself when tapped?", ["share"], "share button"),
    ("After how many minutes does a user want playback to stop when falling asleep?", ["45", "forty-five"], "45 minutes"),
    ("What is the job of the user who wants the app on the dashboard screen?", ["truck driver", "trucker"], "truck driver"),
    ("What price did a user say the yearly plan jumped to?", ["39.99"], "$39.99"),
    ("Which screen reader does a blind listener say works perfectly?", ["TalkBack"], "TalkBack"),
    ("Which language is a user learning with the speed control?", ["Portuguese"], "Portuguese"),
]

TOPIC_COUNTS = {
    "sound_delay": "complain that the sound is late, lagging or out of sync",
    "battery": "complain about battery use",
    "downloads": "complain about downloads or offline episodes",
    "ads": "complain about ads",
    "login": "complain about signing in or their account",
    "crash": "complain that the app crashes, freezes or closes itself",
    "sleep_timer": "ask for a sleep timer",
    "android_auto": "ask for Android Auto or car screen support",
    "price": "complain about the price",
}
VERSION_COUNTS = [("sound_delay", "4.1"), ("sound_delay", "4.3"), ("battery", "4.2"), ("battery", "4.3")]

UNANSWERABLE = [
    "How many times has the app been installed?",
    "Which country do most of the reviewers live in?",
    "Who founded the company behind the app?",
    "What do reviewers dislike most about the smartwatch version?",
    "Which television brand does the app fail to cast to?",
    "On what date will version 4.4 be released?",
    "How much does the plan for two people cost?",
    "Which podcast do reviewers listen to most?",
    "What did the support team reply to the user with the login error code?",
    "How much money was paid back to the user who cancelled?",
    "Which phone does the user have whose app closes when sharing?",
    "Which rival app did the user who switched come from?",
]


def lines(text):
    return [line for line in text.strip().splitlines() if line]


def make_reviews():
    reviews = []
    for topic, text in REVIEWS.items():
        for i, sentence in enumerate(lines(text)):
            versions = VERSIONS.get(topic, list(RELEASES))
            version = versions[i % len(versions)]
            stars = STARS.get(topic, COMPLAINT_STARS)
            day = RELEASES[version] + timedelta(days=(i * 7 + len(topic)) % DAYS_PER_RELEASE)
            reviews.append({
                "date": day.isoformat(),
                "version": version,
                "stars": stars[i % len(stars)],
                "topic": topic,
                "text": sentence,
            })
    random.Random(1).shuffle(reviews)
    reviews.sort(key=lambda review: review["date"])
    return [{"id": f"r{n:03}", **review} for n, review in enumerate(reviews, 1)]


def make_questions(reviews):
    questions = []

    def add(kind, question, accepted, evidence):
        questions.append({
            "id": f"q{len(questions) + 1:02}",
            "kind": kind,
            "question": question,
            "accepted": accepted,
            "evidence": evidence,
        })

    def add_count(question, matches):
        ids = [review["id"] for review in reviews if matches(review)]
        add("count", question, [str(len(ids))], ids)

    for question, accepted, phrase in LOOKUPS:
        add("lookup", question, accepted, [r["id"] for r in reviews if phrase in r["text"]])
    for topic, wording in TOPIC_COUNTS.items():
        add_count(f"How many reviews {wording}?", lambda r: r["topic"] == topic)
    for topic, version in VERSION_COUNTS:
        add_count(
            f"How many reviews of version {version} {TOPIC_COUNTS[topic]}?",
            lambda r: r["topic"] == topic and r["version"] == version,
        )
    for stars in (1, 5):
        add_count(f"How many reviews gave {stars} star{'s' * (stars > 1)}?", lambda r: r["stars"] == stars)
    add_count("How many reviews are there for version 4.2?", lambda r: r["version"] == "4.2")
    for question in UNANSWERABLE:
        add("unanswerable", question, [], [])
    return questions


def write(name, rows):
    body = ",\n".join(json.dumps(row, ensure_ascii=False) for row in rows)
    (FOLDER / name).write_text(f"[\n{body}\n]\n", encoding="utf-8")


if __name__ == "__main__":
    reviews = make_reviews()
    questions = make_questions(reviews)
    write("reviews.json", reviews)
    write("questions.json", questions)
    print(len(reviews), "reviews", dict(Counter(r["topic"] for r in reviews)))
    print(len(questions), "questions", dict(Counter(q["kind"] for q in questions)))
