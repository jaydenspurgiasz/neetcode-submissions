class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        patterns = defaultdict(int)
        users = defaultdict(list)

        visits = [(u, w) for _, u, w in sorted(zip(timestamp, username, website))]
        for v in visits:
            users[v[0]].append(v[1])

        most = ('', '', '')
        for u in users:
            for comb in set(combinations(users[u], 3)):
                if most == ('', '', ''):
                    most = comb
                patterns[comb] += 1
                if patterns[comb] > patterns[most] or (patterns[comb] >= patterns[most] and comb < most):
                    most = comb
        
        return list(most)



