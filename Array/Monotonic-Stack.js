// Source https://itnext.io/monotonic-stack-identify-pattern-3da2d491a61e

export function monotonicStack(compare,arr){
    if (typeof compare !== 'function') {
            throw new Error('MonotonicStack function expects a compare function');
    }
       
    const stack = [];

    for(let elem of arr){

        while(stack.length !== 0 && compare(stack[stack.length-1], elem)){
          stack.pop();
        }

        stack.push(elem)
    }  
    
    return stack;

}


const nums = [2, 3, 7, 11, 5, 17, 19];

function compare(a,b){
    return a-b > 0
}

const res = monotonicStack((a,b) => a-b > 0,nums);

console.log(res)