# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: list[list[int]]) -> TreeNode | None:

        parents  = set()
        childrens= set()

        for parent,_,_ in descriptions:
            parents.add(parent)

        for _,children,_ in descriptions:
            childrens.add(children)
        
        # print(parents)
        # print(childrens)
        


        result = parents - childrens
       # print(result)

        root = result.pop()
        
        all_nodes = parents | childrens

        #print('All nodes : ',all_nodes)

        nodes = {}

        for val in all_nodes:
            nodes[val] = TreeNode(val)
        


        for parent,child,isleft in descriptions:
            if isleft == 1:
                nodes[parent].left = nodes[child]
            elif isleft == 0:
                nodes[parent].right = nodes[child]
        
       # print('Nodes:' ,nodes)

        return nodes[root]