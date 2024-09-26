
  //Definition for a binary tree node.
  function TreeNode(val, left, right) {
      this.val = (val===undefined ? 0 : val)
      this.left = (left===undefined ? null : left)
     this.right = (right===undefined ? null : right)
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


 function BFS(queue, cant, level){
    let dequeue = null;    
    let enqueue_amount = 0;
    let i = 0;
    while( queue.length !== 0 ){
      // deque in bacht
      while(i < cant){
        dequeue = queue.shift(); // Dequeue Firts
      if(dequeue.left !== null){
        queue.push(dequeue.left);
        enqueue_amount++;
      }
      if(dequeue.right !== null){
        queue.push(dequeue.right);
        enqueue_amount++;
      }

        i++; 
    }
        
    level+=1  
    return BFS(queue,enqueue_amount,level);
    
    }
     return level;
  }

/**
 * @param {TreeNode} root
 * @return {number}
 */
 var maxDepth = function(root) {
   if(!root) return 0; 
   return BFS([root],1,0)
};

const array0 = []
const array2 = [1,2,2,3,4,4,3]
const array3 = [1,2,2,null,3,null,3]
const tree = createTreeFromArray(array0)

const result = maxDepth(tree)
console.log(result)