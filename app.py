from flask import Flask ,render_template ,request
from textblob import TextBlob


#create flask application project 

app= Flask(__name__)

#create a Dictionary containing recommendation 
RECOMMENDATIONS = {
    "happy": {
        "label": "Happy / Motivated 😄",
        "tips": [
            "Great energy! Use it to tackle a challenging new topic.",
            "Try a hands-on project or coding exercise.",
            "Watch an advanced-level tutorial video."
        ],
        "resources": [
            "Advanced Python: Decorators & Generators",
            "Build a mini project (to-do app, calculator, etc.)",
            "Explore a new topic you've been curious about"
        ]
    },
    "calm": {
        "label": "Neutral / Calm 🙂",
        "tips": [
            "Good state for steady, focused learning.",
            "Review notes and reinforce fundamentals.",
            "Do a mix of theory and light practice."
        ],
        "resources": [
            "Revise previous week's topics",
            "Read a well-structured article or blog post",
            "Solve a few practice problems"
        ]
    },
    "sad": {
        "label": "Sad / Low 😔",
        "tips": [
            "Be kind to yourself — keep it light today.",
            "Short, low-pressure sessions work best.",
            "Revisit topics you already know well for confidence."
        ],
        "resources": [
            "Watch a short, easy explainer video (10-15 min)",
            "Review flashcards or summaries",
            "Take a 5-minute break between short study bursts"
        ]
    },
    "stressed": {
        "label": "Stressed / Anxious 😰",
        "tips": [
            "Avoid cramming hard topics right now.",
            "Break tasks into very small steps.",
            "Consider a short relaxation break before studying."
        ],
        "resources": [
            "5-minute breathing/relaxation break",
            "Simple recap of one small concept",
            "Organize/plan tasks instead of deep studying"
        ]
    }
}
# Define a function to analysis user mood.

def analyze_mood(text: str):
    blob=TextBlob(text) #create a text blob object from user text 
    polarity=blob.sentiment.polarity

    subjectivity=blob.sentiment.subjectivity


    #convert txt to lowercase
    text_lower = text.lower()


    #list of stress -related words

    Stress_words=[
        "stress" ,
        "anxious",
        "nervous",
        "worried",
        "overwhelmed"
    ]

    #List of sad related words

    sad_words=[
        "sad",
        "down",
        "low",
        "tired",
        "depressed",
        "unmotivated"
    ]

    #Decide user mood as per list
    if any (w in text_lower for w in Stress_words):
       mood="stressed"
    elif any (w in text_lower for w in sad_words) or polarity < -0.2:
       mood ="sad"
    elif polarity > 0.3:
       mood = "happy"
    #otherwise we are showing
    else:
       mood = "calm"
    return mood , round(polarity  ,2 ),round(subjectivity,2)
#Route the Home page
#This ROute works for : GET ,POST methods.


@app.route("/", methods=["GET","POST"])
def home():
   result=None
   if request.method=="POST":
      user_text=request.form.get("mood_text","").strip()
      if user_text:
         mood_key, polarity, subjectivity=analyze_mood(user_text)
         result={
            "input_text": user_text,
            "mood_key":mood_key,
            "polarity":polarity,
            "subjectivity":subjectivity,

            #then merge recommendation
            **RECOMMENDATIONS[mood_key]
         }
   return render_template("index.html",result=result)

if __name__=="__main__":
   app.run(debug=True)