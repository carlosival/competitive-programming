function sumSpecial(arr){
    let sum = 0;

    for(let i = 0;i < arr.length;i++){
        let num = arr[i]
        let val = (arr[i-1] === 10 || arr[i-2] === 10)? num*2 : num
        sum+=val      
    }
    return sum
}


/**
 * @param {number[]} player1
 * @param {number[]} player2
 * @return {number}
 */
var isWinner = function(player1, player2) {
    let sumPLayer1 = sumSpecial(player1)
    let sumPLayer2 = sumSpecial(player2)

    if(sumPLayer1 > sumPLayer2) return 1
    if(sumPLayer2 > sumPLayer1) return 2

    return 0
};

const player1 = [0,4,7,2,0]
const player2 = [2,3,3,0,1]

const res = isWinner(player1, player2)