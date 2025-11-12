Python 3.13.4 (tags/v3.13.4:8a526ec, Jun  3 2025, 17:46:04) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
... class TreeNode:
...     def __init__(self, val=0, left=None, right=None):
...         self.val = val
...         self.left = left
...         self.right = right
... 
... class Codec:
... 
...     def serialize(self, root):
...         """Encodes a tree to a single string."""
...         def dfs(node):
...             if not node:
...                 vals.append("null")
...                 return
...             vals.append(str(node.val))
...             dfs(node.left)
...             dfs(node.right)
...         
...         vals = []
...         dfs(root)
...         return ",".join(vals)
... 
...     def deserialize(self, data):
...         """Decodes your encoded data to tree."""
...         def dfs():
...             val = next(vals)
...             if val == "null":
...                 return None
...             node = TreeNode(int(val))
...             node.left = dfs()
...             node.right = dfs()
...             return node
...         
...         vals = iter(data.split(","))
...         return dfs()
