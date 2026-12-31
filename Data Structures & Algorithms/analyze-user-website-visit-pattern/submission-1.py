class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:

        entries = []

        for i in range (len(username)):

            entries.append((timestamp[i], website[i], username[i]))

        entries.sort()

        mapping = defaultdict(list)

        for _, website, user in entries:
            mapping[user].append(website)

        count = defaultdict(int)

        for user in mapping:
            patterns = set()
            for i in range (len(mapping[user])):
                for j in range (i+1, len(mapping[user])):
                    for k in range (j+1, len(mapping[user])):
                        pattern = (mapping[user][i], mapping[user][j], mapping[user][k])
                        if pattern not in patterns:
                            patterns.add(pattern)
            for pattern in patterns:
                count[pattern] += 1
                            
        
        maxCount = 0
        ret = tuple()
        print(count.items())

        for pattern in count:
            if count[pattern] > maxCount:
                ret = pattern
                maxCount = count[pattern]
            elif count[pattern] == maxCount and pattern < ret:
                ret = pattern

        return list(ret)

        