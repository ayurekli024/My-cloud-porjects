def count_votes(infile):
	liste = [line.rstrip().split(",") for line in infile]
	freq = {}
	for oy in liste1.values():
		if oy in freq:
			freq[oy] += 1
		else:
			freq[oy] = 1
	return freq





def find_winner(votes):
	list1= []
	for i in votes.keys():
		tup01 = (votes[i],i)
		list1.append(tup01)

	return(max(list1)[1])

infile = open(0, 'r')
votes = count_votes(infile)
infile.close()
for i in votes.keys():
	print(i,votes[i])
	
print("Winner:",find_winner(votes))