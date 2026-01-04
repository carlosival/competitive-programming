/**
 * @param {number[]} asteroids
 * @return {number[]}
 */
var asteroidCollision = function(asteroids) {
    
    let stack = []
    
    for(let i = 0; i < asteroids.length; i++){  
     
     if(asteroids[i] < 0){
       let astDestroyed = false;
       let wall = false;
       while(stack.length > 0 && !astDestroyed && !wall){
        let last =  stack.pop()
        if(last > 0 && last > Math.abs(asteroids[i])){
            astDestroyed = true
            stack.push(last)
        }else if(last > 0 && last === Math.abs(asteroids[i])){
            astDestroyed = true
        }else if(last < 0){
            wall = true;
            stack.push(last)
        }
       }

       if(!astDestroyed) stack.push(asteroids[i])

     }else{
         stack.push(asteroids[i])
     }
    }

    return stack
};


const arr = [5,10,-5]
const res = asteroidCollision(arr)
console.log(res)