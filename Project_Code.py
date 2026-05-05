###load the transcript
def load_transcript(filename):
    transcript = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

           #skip all the blank lines
            if line == "":
                continue

            #split lines into three parts
            course_code, title, keywords = line.split("|")
            keyword_list = keywords.split(",")

            #store the courses as a dictionary
            transcript.append({
                "course_code": course_code,
                "title": title,
                "keywords": keyword_list
            })

    return transcript

###load the course catalog
def load_course_catalog(filename):
    catalog = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            #skip blank lines again
            if line == "":
                continue

            #split catalog lines into the course code, title, and keywords
            course_code, title, keywords = line.split("|")
            keyword_list = keywords.split(",")


            #store everything as a dictionary again
            catalog.append({
                "course_code": course_code,
                "title": title,
                "keywords": keyword_list
            })

    return catalog


###print the student transcript

def print_transcript(transcript):
    print("Your transcript:")
    for course in transcript:
        print(course["course_code"] + ": " + course["title"])



# ask the user for their favorite classes

def get_favorite_classes(transcript):
    favorites = []

    print("\nWelcome to Eli's class recomender project! Please enter the course codes of your top 5 favorite classes.")
    print("For example: CS32")

    while len(favorites) < 5:
        favorite = input("Favorite Class " + str(len(favorites) + 1) + ": ").strip().upper()


        #check to see whether the student has already chosen this course
        already_chosen = False
        for course in favorites:
            if course["course_code"] == favorite:
                already_chosen = True

        if already_chosen:
            print("You already chose that class! Please enter a different coourse code.")
            continue

        #check whether the inputed course code is in the transcript file
        found = False
        for course in transcript:
            if course["course_code"] == favorite:
                favorites.append(course)
                found = True
                break

        if not found:
            print("That course code was not found, or is invalid, please try again!")

    return favorites


### recommend courses to take based on the keyword matches

def recommend_courses(transcript, catalog, favorites):
    taken_codes = []
    taken_titles = []


    #keep track of which courses the student has already taken
    for course in transcript:
        taken_codes.append(course["course_code"])
        taken_titles.append(course["title"])

    favorite_keywords = []

    #grab all the keywords from the set of favorite user classes
    for favorite in favorites:
        for keyword in favorite["keywords"]:
            favorite_keywords.append(keyword.strip().lower())

    recommendations = []


    #compare the catalog courses against the user's favorite course keywords
    for course in catalog:
        if course["course_code"] in taken_codes:
            continue

        #don't reccomend a course with the same title as an already taken course
        if course["title"] in taken_titles:
            continue

        score = 0
        matching_keywords = []

        #count how many keywords match between the catalog course and the user's interests
        for keyword in course["keywords"]:
            cleaned_keyword = keyword.strip().lower()

            if cleaned_keyword in favorite_keywords:
                score += 1
                matching_keywords.append(cleaned_keyword)


        #only keep courses that hhave at least 1 matching keyword
        if score > 0:
            recommendations.append({
                "course_code": course["course_code"],
                "title": course["title"],
                "score": score,
                "matching_keywords": matching_keywords
            })

    #sort matches strongest to weakest
    recommendations.sort(key=lambda course: course["score"], reverse=True)

    return recommendations


 # tally up the most common keywords from the student's favorite classes
def print_interest_profile(favorites):
    favorite_keywords = []

    #get the keywords from favorite courses
    for favorite in favorites:
        for keyword in favorite["keywords"]:
            favorite_keywords.append(keyword.strip().lower())

    keyword_counts = {}


    #count the number of times the keyword appears
    for keyword in favorite_keywords:
        if keyword in keyword_counts:
            keyword_counts[keyword] += 1
        else:
            keyword_counts[keyword] = 1

    #sort the keywords from most common to least common
    sorted_keywords = sorted(keyword_counts.items(), key=lambda item: item[1], reverse=True)

    print("\nBased on your favorite classes, your strongest interests seem to be:")
    for keyword, count in sorted_keywords[:5]:
        print(keyword + ":", count)

### test trial!
transcript = load_transcript("transcript.txt")
catalog = load_course_catalog("course_catalog.txt")

print_transcript(transcript)

favorites = get_favorite_classes(transcript)

print("\nThe favorite classes you chose are:")
for course in favorites:
    print(course["course_code"] + ": " + course["title"])

print_interest_profile(favorites)

print("\nCourse catalog loaded!")
print("Number of courses in the catalog:", len(catalog))

##recommendations!

recommendations = recommend_courses(transcript, catalog, favorites)

print("\nRecommended courses:")

if len(recommendations) == 0:
    print("No recommendations found. Try choosing different favorite classes.")
else:
    for course in recommendations[:5]:
        print(course["course_code"] + ": " + course["title"])
        print("Match score:", course["score"])
        print("Recommended because it matches:", ", ".join(course["matching_keywords"]))
        print()
