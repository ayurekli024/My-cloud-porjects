def count_votes(infile):
    votes = {}
    voted_students = {}
    for line in infile:
        line = line.strip()
        if not line:
            continue
        parts = line.split(",")
        student_id = parts[0].strip()
        candidate = parts[1].strip()
        if student_id not in voted_students:
            voted_students[student_id] = True
            if candidate not in votes:
                votes[candidate] = 0
            votes[candidate] += 1
    return votes

def find_winner(votes):
    winner = ""
    max_votes = -1
    for candidate in votes:
        if votes[candidate] > max_votes:
            max_votes = votes[candidate]
            winner = candidate
    return winner

infile = open(0, 'r')
votes = count_votes(infile)
infile.close()

for candidate in votes:
    print(candidate, votes[candidate])

print("Winner:", find_winner(votes))
