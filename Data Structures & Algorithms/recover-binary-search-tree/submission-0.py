# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        # need to find the wrong two nodes, but how
        # bts: leftSubTree <= root <= rightSubTree

        array = []
        def dfs(node):
            if not node:
                return 

            dfs(node.left)
            array.append(node)
            dfs(node.right)
    
        dfs(root)
        print(array)
        first, second = None, None
        for i in range(len(array)-1):
            if array[i].val > array[i+1].val:
                if first == None:
                    first = i
                if first != None:
                    second = i + 1

        array[first].val, array[second].val = array[second].val, array[first].val

    