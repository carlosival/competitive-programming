class Solution:
    def simplifyPath(self, path: str) -> str:

            stack = []
            tmp = ""
            path+="/"
            for i in range(1,len(path)):
                chr = path[i]  
                if chr == "/" and tmp != "":
                    if tmp == ".." and len(stack) > 0:
                        stack.pop()  
                    elif tmp != "." and tmp != "..":
                        stack.append(tmp)                   

                    tmp = ""
                
                else:
                    if chr != "/":
                        tmp += chr

            if not stack:
                return "/"

            return "/" + "/".join(stack)
    
path = "/a/./b/../../c/"
sol = Solution()
res = sol.simplifyPath(path)
print(res)