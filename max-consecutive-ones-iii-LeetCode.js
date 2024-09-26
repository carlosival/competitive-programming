var SlidingDinamicWindows= function(nums,k){

    let start = 0 
    let flip = 0;
    let long = 0;
    let max = 0; 
     for(let i= 0; i < nums.length; i++){
        if(flip < k || nums[i] === 1){
           if(nums[i] === 0) flip++

        }else{
          while(nums[start] !== 0){
            start++;
          }
          // If stop is because I found first zero
          // The sub array start first zero position +1
          start+=1
        }
        
        long = (i - start)+1;
        max = Math.max(long,max) 
  
     }
     return max;
  }
  
 const nums = [0]; 
 const k = 1
 const res = SlidingDinamicWindows(nums,k)

 console.log(res)