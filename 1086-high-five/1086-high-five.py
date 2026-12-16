class Solution:
    def highFive(self, items: list[list[int]]) -> list[list[int]]:
        items.sort(key=lambda x: (x[0], -x[1]))

        res = []
        prev_id = 0
        score_count = 0
        score_total = 0
        for i, score in items:
            if i != prev_id:
                if score_count == 5:
                    res.append([prev_id, score_total // 5])
                score_count = 0
                score_total = 0
                prev_id = i
            if score_count < 5:
                score_count += 1
                score_total += score
                
        if score_count == 5:
            res.append([prev_id, score_total // 5])

        return res