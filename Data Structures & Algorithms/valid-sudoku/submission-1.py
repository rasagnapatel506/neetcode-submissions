class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols=[set() for i in range(9)]
        box=[set() for i in range(9)]

        for i in range(9):
            for j in range(9):
                num=board[i][j]
                if num==".":
                    continue
                boxindex = (i // 3) * 3 + (j // 3)

                if num in rows[i] or num in cols[j] or num in box[boxindex]:
                    return False
                rows[i].add(num)
                cols[j].add(num)
                box[boxindex].add(num)
        return True

        