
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

function findMaxBST(root) {
    
  if(root === null ){
      return null
  }
  if(root.right === null){
   return root
  }else{
   return findMaxBST(root.right)
  }
   
  }

function findMinBST(root) {
    
  if(root === null ){
        return null
  }
  if(root.left === null){ 
    return root
  }else{
  
  return findMinBST(root.left)
  }
    
  }

  function detachMinBST(root, obres) {
    
    if(root === null ){
          return null
    }
    if(root.left === null){ // It is a Left Leaf Node return null
      obres.res = root;
      return null
    }
    
    root.left = detachMinBST(root.left, obres)
    return root
    
  }



/**
 * @param {TreeNode} root
 * @param {number} key
 * @return {TreeNode}
 */
function deleteNode(root, key) {
  if(root === null){
       return root;
  }else if( key > root.val){
    root.right = deleteNode(root.right,key)

  }else if(key < root.val){
    root.left = deleteNode(root.left,key)
  }else { //I found the node
    // if it's a root node
    if(root.left === null && root.right === null){
      return null
    }
    if(root.left === null ){
      return root.right
    }
    if(root.right === null){
      return root.left
    }
    if(root.left !== null && root.right !== null){
      
      let min = findMinBST(root.right); 
      root.val = min.val
      root.right = deleteNode(root.right, min.val)
    }
  }
  return root;
};

let root = [4,2,7,1,3];
let root1 = [40,20,60,10,30,50,70];
let root2 = [4,2,7,1,3,null,null,null,null,null,null];
let root3 = [5,3,6,2,4,null,7];
let root4 = [2,1]
let val6 = 2
let val2 = 5;
let val1 = 25;
let val3 = 5;
let val4 = 3;
let val5 = 0;
let tree = createTreeFromArray(root4);

const res = deleteNode(tree, val6)