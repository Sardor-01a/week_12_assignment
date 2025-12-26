def find_highest_score(filename):
    print("Processing scores...")

    highest_score = 0

    with open(filename, "r") as file:
        for line in file:
            try:
                score = int(line.strip())

                if score > highest_score:
                    highest_score = score
                    print("Found new high score:", score)

            except:
                pass

    print("---------------------")
    print("Final High Score:", highest_score)


find_highest_score("scores.txt")