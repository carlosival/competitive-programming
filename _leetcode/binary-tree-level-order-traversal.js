
 // Definition for a binary tree node.
  function TreeNode(val, left, right) {
      this.val = (val===undefined ? 0 : val)
      this.left = (left===undefined ? null : left)
      this.right = (right===undefined ? null : right)
  }
 
/**
 * @param {TreeNode} root
 * @return {number[][]}
 */
function levelOrder(root) {
    if (root === null){
        return [];
    }
    const queue = [];
    let pushed = 1;    
    queue.push(root)
    const result = []

    while(queue.length !==0){
        let tmparr = [];
        let tmpcount = 0;
        for(let i = 0; i < pushed; i++){
            // Deque
           let node = queue.shift();
           tmparr.push(node.val)
           if(node.left !== null){
            queue.push(node.left);
            tmpcount++;
           } 
           if(node.right !== null){
            queue.push(node.right);
            tmpcount++;
           } 
        }
        // actualiza how many pushed by level
        pushed = tmpcount
        result.push(tmparr);
    }
  
    return result;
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

  const array = [3,9,20,null,null,15,7];
  const root = createTreeFromArray(array);

  const res = levelOrder(root);

  console.log(res);