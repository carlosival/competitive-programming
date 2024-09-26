/**
 * @param {string} senate
 * @return {string}
 */
var predictPartyVictory = function(senate) {
    const radQueue = [];
    const dirQueue = [];
    let last = senate.length
    for(let i = 0; i < senate.length;i++){
        if(senate[i] === 'R'){
            radQueue.push(i)
        }else{
            dirQueue.push(i)
        }
    }

    while(radQueue.length > 0 && dirQueue.length > 0){
         let r = radQueue.shift()
         let d = dirQueue.shift()
         
         if(r < d){
            radQueue.push(last++)
         }else{
            dirQueue.push(last++)
         }
        } 
        
        return radQueue.length > 0 ? 'Radiant' : 'Dire'; 
}

const senate = "D"

const res = predictPartyVictory(senate);
console.log(res)

