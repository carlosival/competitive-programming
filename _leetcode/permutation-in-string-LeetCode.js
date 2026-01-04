/**
 * @param {string} s1
 * @param {string} s2
 * @return {boolean}
 */
 var checkInclusion = function(s1, s2) {

    let apperence = new Map();
    let windows = new Map();
    let stop = false;

    // Add s1 to hashMap to count how man time appearse a letter.
    for(const element of s1){
        if(apperence.has(element)){
            apperence.set(element,apperence.get(element)++);
        }else{
            apperence.set(element);
        }
    }

    // Create a Init Window of size s1.lenght
    let arrBuffer = []
    let i = 0;
    for(i = 0; s1.length; i++){
        arrBuffer.push(s2[i]);
        if(!windows.has(s2[i])){
            windows.set(s2[i],1)
        }else{
            windows.set(s2[i],++windows.get(s2[i]))
        }
    }

    // Check is firts buffer is ok
    stop = arrBuffer.every(elem =>{
    return  apperence.has(elem) && windows.has(elem) && (apperence.get(elem) === windows.get(elem))
    })

    if(!stop){ // check one to one
        for(let j = i; j < s2.length; j++){
           // delete del buffer 
           let del = arrBuffer.shift();
            if(windows.get(del) === 1){
               windows.delete(del);
            }else{
               windows.set(del,--windows.get(del)) 
            }

            // add to buffer
            arrBuffer.push()

        }
    }
    


   return stop;
};

let s1 = "adc"; let s2 = "dcda"

let res = checkInclusion(s1,s2)

console.log(res);