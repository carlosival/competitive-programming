
 // Definition for a binary tree node.
 class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
}


 
/** Only valid for Trees you not need to check If the node is already visited */
function DFS(stack){
  let current = null;
  while( stack.length !== 0 ){ 
    // deque
   current = stack.pop();
   console.log(current.val)
   if(current.left !== null){
    stack.push(current.left)
    DFS(stack)
   }
   if(current.right !== null){
    stack.push(current.right)
    DFS(stack)
   }
  } 
}

function DFSRecursive(root){
   if(root === null){
       return null;  
   }
   console.log(root);
   
   DFSRecursive(root.left);
   DFSRecursive(root.right);

}

function depthTree(root){
    if(root === null){
        return [];  
    }
    
    
    
   const leftpath = depthTree(root.left);
   const rightpath = depthTree(root.right);

   const longest = (leftpath.length > rightpath.length)?  leftpath  : rightpath

   longest.push(root)

   return longest
}


function diameterTree(root, obj){
    if(root === null){
        return 0;  
    }
    
    const largestleftsize = diameterTree(root.left,obj);
    const largestrightsize = diameterTree(root.right,obj);
    
    const diameter = largestleftsize + largestrightsize;
    
    // Update the global max if is longhestpath is bigger
    obj.max = Math.max(obj.max, diameter)
    
    return Math.max(largestleftsize,largestrightsize) + 1;
}



function parent_(i){
  if(i==0){ // if index is 0 is the element root, do not have parent
    return -1;
  }
   return Math.floor((i-1)/2)

}  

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
//const array1 = [1,2,2]
const array2 = [1,2,3,4,5,null,null,6,7]
const array3 = [1,2,2,null,3,null,3]
const array4 = [1,2,3,4,5]
const array5 = [1]
const tree = createTreeFromArray(array4)
//const isPali = isPalindrome([null, new TreeNode(1),null, new TreeNode(1)])
//DFS([tree])
//DFSRecursive(tree)
//console.log(result);

//const deep = depthTree(tree);
const obj = {max:0}
const maxDiameter = diameterTree(tree, obj)

console.log(obj.max)