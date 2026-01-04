/**
 * @param {number[]} costs
 * @param {number} k
 * @param {number} candidates
 * @return {number}
 */
var totalCost = function(costs, k, candidates) {
    
    const front = []
    const back = []
    let cost = 0;

    let i = 0;
    let j = costs.length-1;
    let cant = 0;

    while(i < j && cant < candidates){

        front.push(costs[i])
        back.push(costs[j])
        i++;
        j--
        cant++
    }

    if( i === j && cant < candidates){
        front.push(costs[i])
    }


    let session = 0
    
    while(session < k){

        get_front = 1
        get_back = 2


        if(!front.isEmpty() && !back.isEmpty() && front.top < back.top){
            cost+= front.pop()
            front.push(costs[i++])
        }    

        session ++
    }


    return cost
};