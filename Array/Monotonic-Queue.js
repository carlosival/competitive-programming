/**
 * Referencia y Consulta
 * https://jojozhuang.github.io/algorithm/data-structure-monotonic-queue/
 * https://medium.com/algorithms-and-leetcode/monotonic-queue-explained-with-leetcode-problems-7db7c530c1d6 
 */


function increasingMonoticQeue(array){

let smallfromRight = new Array(array.length)
for (let index = 0; index < smallfromRight.length; index++) {
     smallfromRight[index] = -1;   
}

let smallfromLeft = new Array(array.length)
for (let index = 0; index < smallfromLeft.length; index++) {
    smallfromLeft[index] = -1;   
}

let qeue = [];

array.forEach((element, index) => {
    while((qeue.length !== 0) && (array[qeue[qeue.length-1]] >= element) ){
      smallfromRight[qeue.pop()] = element;
    }

    if(qeue.length !== 0){
        console.log(qeue[qeue.length-1])
        smallfromLeft[index] = array[qeue[qeue.length-1]];
    }
    qeue.push(index);

});

 return {smallfromLeft, smallfromRight}

}


function decreasingMonoticQeue(array){

    let largestfromRight = new Array(array.length)
    let largetsfromLeft = new Array(array.length)
    let queue = [];
    
    array.forEach((element, index) => {
        while(!qeue.length && qeue[qeue.length -1] <= element ){
          largestfromRight[qeue.pop()] = element;
        }
    
        if(qeue.length){
            largetsfromLeft[index] = qeue[qeue.length -1];
        }else{
            largetsfromLeft[index] = -1;
        }
    
        qeue.push(index);
    
    });
    
     return {largetsfromLeft, largestfromRight}
    
    }

    const A = [5, 3, 1, 2, 4]

    const increase_res = increasingMonoticQeue(A); 
    const decrease_res = decreasingMonoticQeue(A);
    
    console.log("left:",increase_res.smallfromLeft)
    console.log("right:",increase_res.smallfromRight)


