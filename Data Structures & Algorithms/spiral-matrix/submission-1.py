class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rows, cols = len(matrix), len(matrix[0])
        # directions # left, right, up, down
        leftB, rightB, upB, downB = 0, len(matrix[0])-1, 0, len(matrix)-1
        res = []
        r, c = 0, 0
        while leftB <= rightB and upB <= downB:
            print("leftB", leftB)
            print("rightB", rightB)
            print("upB", upB)
            print("downB", downB)
            print("r", r)
            print("c", c)
            # go right until hit the right side wall -> down
            for c in range(leftB, rightB+1):
                res.append(matrix[upB][c])
            upB += 1
            # go down until hit the bot wall -> left
            for r in range(upB, downB+1):
                res.append(matrix[r][rightB])
                r += 1
            rightB -= 1
            if not (leftB <= rightB and upB <= downB):
                break
            # go left until hit the left wall -> up
            for c in range(rightB, leftB-1, -1):
                res.append(matrix[downB][c])
            downB -= 1

            print("upB", upB)
            print("r", r)
            print("c", c)
            # go up until hit the up side wall -> right
            for r in range(downB, upB-1, -1):
                res.append(matrix[r][leftB])
                r -= 1
            leftB += 1

        return res