function isPlayable(pos,arr){
    if(arr[pos] === arr[pos+1] && arr[pos] === arr[pos-1]) return true
    return false
   }
   
   
   /**
    * @param {string} colors
    * @return {boolean}
    */
   var winnerOfGame = function(colors) {
      let alicePlays = 0
      let bobPlays = 0
   
      for(let i = 1; i < colors.length-1;i++){
          if(arr[pos] === 'A' && isPlayable(i,colors)){
              alicePlays++;
          }
   
          if(arr[pos] === 'B' && isPlayable(i,colors)){
              bobPlays++;
          }
      }
      
      return alicePlays > bobPlays
   
   };


const colors = "AAABABB"

const res = winnerOfGame(colors)

console.log(res)