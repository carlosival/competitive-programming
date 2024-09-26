
 // Definition for a binary tree node.
  class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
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




function inOrder(root, list){
    if(root === null){
        return;
    }
    
    inOrder(root.left,list);
    list.push(root.val);
    inOrder(root.right,list);

}

function preOrder(root, list){
    if(root === null){
        return;
    }
    
    list.push(root.val);
    preOrder(root.left,list);
    preOrder(root.right,list);
}

function postOrder(root, list){
    if(root === null){
        return;
    }
       
    postOrder(root.left,list);
    postOrder(root.right,list);
    list.push(root.val);
}
/** 
 * Using recursion need to know height of tree. It can be found in O(n).
 * The Overall complexity is 2N. N to find the height and N to reach all nodes
*/
function levelOrder(root){
    function height(root){
        if(root === null){
          return 0;
        } 
       // One line of code
       return Math.max(height(root.left), height(root.right)) + 1;
      
      }
    function printLevel(root,level){
       if(root === null){
         return;
       }else if(level === 0){
         //process the node
         console.log(root.val)
       }else{
         printLevel(root.left, level-1)
         printLevel(root.right, level-1)
       }
    }
    
   
    const Height = height(root)
    for(let i=0; i <= Height; i++){
        printLevel(root,i)    
    }   
}






const array = [1,2,3,4,5,6,7]
const array1 = [1,2,2,null,3,null,3]
const tree = createTreeFromArray(array)

const resultList = []  
BFS(tree,resultList)
console.log(resultList);