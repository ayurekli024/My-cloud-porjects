def count_votes(infile):
	liste = [line.rstrip("\n").split(",") for line in infile]
	#[["101", "ali"], ... 
	student_data = {}
	student_data[group[0]] = {group[0]:{"counted": False, "candidate": group[1]} for group in liste}

	freq = {}
	for key in student_data.keys():
		if not student_data[key]["counted"]:
			freq[student_data[key]["candidate"]] = freq.get(student_data[key]["candidate"], 0) + 1
			student_data[key]["counted"] = True
	print(freq)

def find_winner(votes):
	list1= []
	for i in votes.keys():
		tup01 = (votes[i],i)
		list1.append(tup01)

	return(max(list1)[1])

infile = open(0, 'r')
votes = count_votes(infile)
infile.close()
count_votes(votes)

"""for i in votes.keys():
	print(i,votes[i])
	
print("Winner:",find_winner(votes))'''"""