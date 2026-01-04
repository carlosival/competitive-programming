
 // Definition for a binary tree node.
class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
}



/**
 * @param {TreeNode} root
 * @return {string[]}
 */
function binaryTreePaths(root,path, Paths) {
   if(root === null){
       return;
   }
    
   path.push(root.val);
   binaryTreePaths(root.left,path,Paths)
   binaryTreePaths(root.right,path,Paths)
   
   if(root.left === null && root.right === null){ // Node if Leaf add to path to All Paths array
     Paths.push(path.join("->"))
   } 

   path.pop();
};

function leftchild(i,size){
    
    return 2*i+1 < size? 2*i+1: -1 ;
  
  } 
  
  function rightchild(i,size){
    return 2*i+2 < size? 2*i+2: -1;
  
  } 

function createTreeFromArray(arr){
    let treenodeList =[]
    let indexl = 0;
    let indexr = 0;
    let parent = null;
    let rchild = null;
    let lchild = null;
    for(let i = 0; i<arr.length; i++){
      parent = i===0? new TreeNode(arr[i]): treenodeList[i]  
      indexr = rightchild(i, arr.length)
      indexl = leftchild(i, arr.length)
      rchild = indexr!==-1 && arr[indexr] !== null? new TreeNode(arr[indexr]) : null
      lchild = indexl!==-1 && arr[indexl] !== null?  new TreeNode(arr[indexl]) : null
      if(parent){parent.left = lchild;}
      if(parent){parent.right = rchild;}
      treenodeList[i] = parent;
      if(indexr !== -1){treenodeList[indexr] = rchild;}
      if(indexl !== -1){treenodeList[indexl] = lchild; }
      
    }

    return treenodeList[0];
    
}



const array = [1,2,3,4,5,6,7]
const array1 = [1,2,2,null,3,null,3]
const tree = createTreeFromArray(array)

let paths = []
binaryTreePaths(tree,[],paths)

console.log(paths)