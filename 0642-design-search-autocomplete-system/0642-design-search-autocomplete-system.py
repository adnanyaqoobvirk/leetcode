class AutocompleteSystem:

    def __init__(self, sentences: list[str], times: list[int]):
        self.s = []
        self.trie = {}
        self.freq = defaultdict(int)
        for s, f in zip(sentences, times):
            t = self.trie
            self.freq[s] = f
            for c in s:
                if c not in t:
                    t[c] = {"$": []}
                t = t[c]
                t["$"].append((-f, s))
                t["$"].sort()
                if len(t["$"]) > 3:
                    t["$"].pop()
            t["#"] = s
        

    def input(self, c: str) -> list[str]:
        if c == "#":
            s = "".join(c[0] for c in self.s)
            self.freq[s] += 1
            f = self.freq[s]
            for c, t in self.s:
                if (-f + 1, s) in t["$"]:
                    t["$"].remove((-f + 1, s))
                t["$"].append((-f, s))
                t["$"].sort()
                if len(t["$"]) > 3:
                    t["$"].pop()
            self.s = []
            return []
        else:
            if not self.s:
                t = self.trie
                if c not in t:
                    t[c] = {"$": []}
                self.s.append((c, t[c]))
            else:
                t = self.s[-1][1]
                if c not in t:
                    t[c] = {"$": []}
                self.s.append((c, t[c]))
            return [c[1] for c in self.s[-1][1]["$"]]


# Your AutocompleteSystem object will be instantiated and called as such:
# obj = AutocompleteSystem(sentences, times)
# param_1 = obj.input(c)