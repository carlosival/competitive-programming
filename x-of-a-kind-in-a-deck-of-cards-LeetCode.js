function gcd(a,b){
    if(b === 0) return a
    while( b !==0){
     let remeinder = a%b
     a = b
     b = remeinder
    }

    return a
}

/**
 * @param {number[]} deck
 * @return {boolean}
 */
var hasGroupsSizeX = function(deck) {
     const map = new Map();
    
    for(const element of deck){
        if(map.has(element)){
            map.set(element, map.get(element) + 1)
        }else{
            map.set(element,1)
        }
        
    }

const iterator = map.values();     
let prev =  iterator.next();
let current = iterator.next();
let result = prev.value

while(current.done !== true && result > 1){
    result = gcd(result, current.value)
    current = iterator.next()
}

  return result > 1; 
};

const deck = [1,2,3,4,4,3,2,1];

const res = hasGroupsSizeX(deck);
console.log(res)